"""The launch index in Qdrant: every pump.fun launch's name embedding, with when it launched and when
it took off, searchable by similarity inside a time window. The proposal's "embeddings in Qdrant";
the agent's `similar_launches` tool asks it, and `parity` checks it gives the meta_ and vamp_ columns
the build computed by brute force.

Qdrant runs self-hosted in Docker, on this machine only:

    docker run -d --name trader-qdrant --restart unless-stopped -p 127.0.0.1:6333:6333 \\
        -p 127.0.0.1:6334:6334 -v trader-qdrant-data:/qdrant/storage qdrant/qdrant:v1.13.4

The storage is a Docker volume, not a Windows folder: Qdrant needs a Linux file system, and on a
folder mounted from Windows it stored blocks of all-zero vectors (2026-11-01).

    python -m collect.qdrant_index build                    # upload every launch list (files already in are skipped)
    python -m collect.qdrant_index parity --wallet decu     # the meta_/vamp_ columns again, from the index
    python -m collect.qdrant_index similar --coin <mint> --at "2026-10-13 20:40:00" [--hours 6]

Each launch is one point. Its id comes from its mint, so uploading a file twice changes nothing.
Payload: mint, name, symbol, creator, created_s, and x5_s / completed_s when the coin reached 5x or
finished its curve (left out when it never did). Searches can be limited to a launch-time window and
to coins that had taken off by a given moment, which is all the meta and vamp questions need.
"""
import argparse, csv, glob, math, os, sys, tomllib, uuid
from datetime import datetime, timezone

import numpy as np

from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT
DATA = DATA_DIR
HOUR, DAY = 3600.0, 86_400.0


def settings():
    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    s = cfg["similarity"]
    return s.get("qdrant_url", "http://127.0.0.1:6333"), s.get("qdrant_collection", "launches"), s


def client(url=None, grpc=False):
    """Searches go over HTTP; the bulk upload over gRPC (port 6334), several times faster."""
    from qdrant_client import QdrantClient
    return QdrantClient(url=url or settings()[0], timeout=300, prefer_grpc=grpc, grpc_port=6334)


def reachable():
    """True when the launch index answers and has its collection. The study's similar_launches tool needs
    it; the index lives in Docker, which does not start by itself after the computer restarts."""
    import requests
    url, coll, _ = settings()
    try:
        return requests.get(f"{url}/collections/{coll}", timeout=3).status_code == 200
    except requests.RequestException:
        return False


def point_id(mint):
    return str(uuid.UUID(bytes=__import__("hashlib").md5(mint.encode()).digest()))


def num(text):
    try:
        v = float(text)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def ensure_collection(qc, name, dims):
    from qdrant_client import models as m
    if qc.collection_exists(name):
        return
    qc.create_collection(
        name,
        vectors_config=m.VectorParams(size=dims, distance=m.Distance.COSINE, on_disk=True),
        quantization_config=m.ScalarQuantization(scalar=m.ScalarQuantizationConfig(type=m.ScalarType.INT8, always_ram=True)),
        hnsw_config=m.HnswConfigDiff(m=16, ef_construct=100),
    )
    for field, kind in (("created_s", m.PayloadSchemaType.FLOAT), ("x5_s", m.PayloadSchemaType.FLOAT),
                        ("completed_s", m.PayloadSchemaType.FLOAT), ("mint", m.PayloadSchemaType.KEYWORD),
                        ("creator", m.PayloadSchemaType.KEYWORD)):
        qc.create_payload_index(name, field, field_schema=kind)


def stored_right(qc, name, rows, vectors, every=97):
    """Whether every `every`-th launch of a file is in the index with the file's own vector (a bad
    batch of 2,000 has about 20 of them). A launch in two overlapping files has the same name, so the
    same vector, in both."""
    idx = list(range(0, len(rows), every))
    for k in range(0, len(idx), 500):
        chunk = idx[k:k + 500]
        got = {p.payload["mint"]: p.vector for p in qc.retrieve(name, ids=[point_id(rows[i]["mint"]) for i in chunk],
                                                                  with_vectors=True, with_payload=True)}
        for i in chunk:
            v, want = got.get(rows[i]["mint"]), np.asarray(vectors[i], dtype=np.float32)
            norm = np.linalg.norm(want)
            if v is None or not norm or float(np.asarray(v, dtype=np.float32) @ (want / norm)) < 0.999:
                return False
    return True


def launch_files():
    out = []
    for path in sorted(glob.glob(os.path.join(DATA, "launches", "launches_*.csv"))):
        npy = path[:-4] + ".npy"
        if os.path.exists(npy):
            out.append((path, npy))
    return out


def build(batch=2000):
    from qdrant_client import models as m
    url, name, s = settings()
    qc, bulk = client(url), client(url, grpc=True)
    ensure_collection(qc, name, int(s["dims"]))
    total = 0
    for path, npy in launch_files():
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        vectors = np.load(npy, mmap_mode="r")
        if len(vectors) != len(rows):
            raise SystemExit(f"{npy} has {len(vectors)} vectors for {len(rows)} launches; rerun the embed step")
        created = [num(r["created_at"]) for r in rows]
        lo, hi = min(c for c in created if c is not None), max(c for c in created if c is not None)
        have = qc.count(name, count_filter=m.Filter(must=[m.FieldCondition(key="created_s", range=m.Range(gte=lo, lte=hi))]),
                        exact=True).count
        if have >= len({r["mint"] for r in rows}) and stored_right(qc, name, rows, vectors):
            print(f"  {os.path.basename(path)}: already in ({have:,} launches)", flush=True)
            total += have
            continue
        payloads, ids = [], []
        for i, r in enumerate(rows):
            payload = {"mint": r["mint"], "name": r["name"], "symbol": r["symbol"], "creator": r["creator"],
                       "created_s": created[i]}
            for key, col in (("x5_s", "x5_at"), ("completed_s", "completed_at")):
                v = num(r.get(col))
                if v is not None:
                    payload[key] = v
            payloads.append(payload)
            ids.append(point_id(r["mint"]))
        # Each batch sent and confirmed in turn. qdrant-client's upload_collection stored all-zero vectors
        # on 2026-11-01: for most points with parallel workers, and for whole early batches in one stream
        # while the server was busy indexing, both without raising. Every file is checked after.
        for k in range(0, len(rows), batch):
            result = bulk.upsert(name, wait=True, points=m.Batch(
                ids=ids[k:k + batch], vectors=np.asarray(vectors[k:k + batch], dtype=np.float32).tolist(),
                payloads=payloads[k:k + batch]))
            if str(getattr(result, "status", "completed")).lower().split(".")[-1] != "completed":
                raise SystemExit(f"{os.path.basename(path)}: batch at row {k} came back {result.status}")
        if not stored_right(qc, name, rows, vectors):
            raise SystemExit(f"{os.path.basename(path)}: the stored vectors do not match the file's; not going on")
        total += len(rows)
        print(f"  {os.path.basename(path)}: {len(rows):,} launches uploaded", flush=True)
    info = qc.get_collection(name)
    print(f"{name}: {info.points_count:,} points, {info.indexed_vectors_count or 0:,} indexed, status {info.status}", flush=True)


def vector_of(qc, name, mint):
    got = qc.retrieve(name, ids=[point_id(mint)], with_vectors=True, with_payload=True)
    return (np.asarray(got[0].vector, dtype=np.float32), got[0].payload) if got else (None, None)


def window_filter(lo, hi, risen_by=None, exclude_mint=None):
    from qdrant_client import models as m
    must = [m.FieldCondition(key="created_s", range=m.Range(gte=lo, lt=hi))]
    should = None
    if risen_by is not None:
        should = [m.FieldCondition(key="x5_s", range=m.Range(lt=risen_by)),
                  m.FieldCondition(key="completed_s", range=m.Range(lt=risen_by))]
    must_not = [m.FieldCondition(key="mint", match=m.MatchValue(value=exclude_mint))] if exclude_mint else None
    return m.Filter(must=must, should=should, must_not=must_not)


def search(qc, name, vector, flt, limit, threshold=None, exact=False):
    from qdrant_client import models as m
    # The quick search compares compressed (int8) vectors; the best are scored again on the full ones,
    # so a similarity is a true cosine (at most 1).
    params = m.SearchParams(exact=True) if exact else m.SearchParams(
        quantization=m.QuantizationSearchParams(rescore=True, oversampling=2.0))
    return qc.query_points(name, query=vector.tolist(), query_filter=flt, limit=limit, score_threshold=threshold,
                           search_params=params, with_payload=True).points


def similar(coin, at_s, hours=6.0, top=10, qc=None, name=None):
    """The `top` launches most like `coin` by name, launched in the `hours` before `at_s` (never after:
    nothing past the moment is visible). Each with how long before the moment it launched and whether it
    had reached 5x or finished its curve by then. None when the coin is not in the index."""
    url, coll, _ = settings()
    qc, name = qc or client(url), name or coll
    vector, payload = vector_of(qc, name, coin)
    if vector is None:
        return None
    hits = search(qc, name, vector, window_filter(at_s - hours * HOUR, at_s, exclude_mint=coin), top * 5)
    # Launch bots create the same name many times at once: one entry per name and ticker, with how many
    # launched, the most recent and the earliest, and whether any of them had taken off by the moment.
    groups = {}
    for h in hits:
        p = h.payload
        rose = any(p.get(k) is not None and p[k] < at_s for k in ("x5_s", "completed_s"))
        g = groups.setdefault((p["name"], p["symbol"]), {"name": p["name"], "symbol": p["symbol"], "similarity": 0.0,
                                                          "copies": 0, "latest_s_before": None, "earliest_s_before": None,
                                                          "had_taken_off": False, "mint": p["mint"]})
        before = round(at_s - p["created_s"], 1)
        g["similarity"] = max(g["similarity"], round(min(h.score, 1.0), 4))
        g["copies"] += 1
        g["latest_s_before"] = before if g["latest_s_before"] is None else min(g["latest_s_before"], before)
        g["earliest_s_before"] = before if g["earliest_s_before"] is None else max(g["earliest_s_before"], before)
        g["had_taken_off"] |= rose
    out = sorted(groups.values(), key=lambda g: -g["similarity"])[:top]
    return {"coin": coin, "name": payload.get("name"), "symbol": payload.get("symbol"), "similar": out}


def parity(wallet, n, seed=0):
    """The meta_ and vamp_ columns of n of the wallet's rows, again from the index (exact search), against
    the build's brute-force values."""
    import pandas as pd
    url, coll, s = settings()
    qc = client(url)
    df = pd.read_csv(os.path.join(DATA, "final", f"{wallet}.csv"), low_memory=False,
                     usecols=lambda c: c in {"coin", "t", "label", "coin_name", "coin_ticker", "meta_similar_6h",
                                             "meta_best_similarity_6h", "vamp_rising_similar", "vamp_best_similarity"})
    df = df[df["meta_similar_6h"].notna()].sample(min(n, len(df)), random_state=seed)
    agree = {"meta_similar_6h": 0, "meta_best_similarity_6h": 0, "vamp_rising_similar": 0, "vamp_best_similarity": 0}
    checked = 0
    for _, r in df.iterrows():
        t = pd.Timestamp(r["t"].replace(" UTC", "")).tz_localize("UTC").timestamp()
        vector, payload = vector_of(qc, coll, r["coin"])
        if vector is None:
            continue
        checked += 1
        flt = window_filter(t - 6 * HOUR, t, exclude_mint=r["coin"])
        meta = search(qc, coll, vector, flt, limit=100_000, threshold=s["meta_threshold"], exact=True)
        best = search(qc, coll, vector, flt, limit=1, exact=True)
        launched = payload["created_s"]
        vf = window_filter(launched - DAY, launched, risen_by=t, exclude_mint=r["coin"])
        vamps = search(qc, coll, vector, vf, limit=100_000, threshold=s["vamp_threshold"], exact=True)
        vbest = search(qc, coll, vector, vf, limit=1, exact=True)
        got = {"meta_similar_6h": len(meta), "meta_best_similarity_6h": best[0].score if best else None,
               "vamp_rising_similar": len(vamps), "vamp_best_similarity": vbest[0].score if vbest else None}
        for k, v in got.items():
            want = r[k]
            if k.endswith("similar_6h") or k.endswith("rising_similar"):
                ok = (pd.isna(want) and v == 0) or (not pd.isna(want) and abs(int(want) - v) <= max(1, 0.02 * v))
            else:
                ok = (pd.isna(want) and v is None) or (v is not None and not pd.isna(want) and abs(float(want) - v) < 2e-3)
            agree[k] += bool(ok)
    print(f"{wallet}: {checked} rows checked against the index (exact search)")
    for k, v in agree.items():
        print(f"  {k}: {v} of {checked} agree ({v / max(1, checked):.0%})")
    return checked, agree


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build")
    p = sub.add_parser("parity")
    p.add_argument("--wallet", required=True)
    p.add_argument("--n", type=int, default=300)
    q = sub.add_parser("similar")
    q.add_argument("--coin", required=True)
    q.add_argument("--at", required=True, help="the moment, UTC: YYYY-MM-DD HH:MM:SS")
    q.add_argument("--hours", type=float, default=6.0)
    a = ap.parse_args()
    if a.cmd == "build":
        build()
    elif a.cmd == "parity":
        parity(a.wallet, a.n)
    else:
        at = datetime.fromisoformat(a.at).replace(tzinfo=timezone.utc).timestamp()
        got = similar(a.coin, at, a.hours)
        if not got:
            raise SystemExit("that coin is not in the index")
        print(f"{got['name']} ({got['symbol']}): launches most like it in the {a.hours:g} h before {a.at}")
        for s in got["similar"]:
            print(f"  {s['similarity']:.3f}  {s['name']} ({s['symbol']}) x{s['copies']}, {s['latest_s_before'] / 60:.0f} min before"
                  + (", had taken off" if s["had_taken_off"] else ""))


if __name__ == "__main__":
    main()
