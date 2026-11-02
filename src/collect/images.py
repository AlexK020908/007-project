"""Downloads each row coin's image (the address Codex gave) into data/images/, for image features
later (the proposal's CLIP extension). Only images not yet downloaded are fetched.
"""
import csv
import os
import time

import requests

MAX_BYTES = 3_000_000
EXTENSIONS = {"image/png": ".png", "image/jpeg": ".jpg", "image/webp": ".webp", "image/gif": ".gif", "image/svg+xml": ".svg"}


def download(mints_to_urls, folder):
    os.makedirs(folder, exist_ok=True)
    index_path = os.path.join(folder, "index.csv")
    done = set()
    if os.path.exists(index_path):
        with open(index_path, newline="", encoding="utf-8") as f:
            done = {r["mint"] for r in csv.DictReader(f)}
    todo = [(m, u) for m, u in sorted(mints_to_urls.items()) if u and m not in done]
    print(f"    images: {len(todo)} to download ({len(done)} done before)")
    http = requests.Session()
    new = not os.path.exists(index_path)
    with open(index_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["mint", "file", "status"])
        if new:
            writer.writeheader()
        for i, (mint, url) in enumerate(todo, 1):
            try:
                r = http.get(url, timeout=20, stream=True)
                kind = (r.headers.get("content-type") or "").split(";")[0].strip()
                body = r.raw.read(MAX_BYTES + 1, decode_content=True)
                if r.status_code != 200 or len(body) > MAX_BYTES:
                    writer.writerow({"mint": mint, "file": "", "status": f"http {r.status_code}" if r.status_code != 200 else "too big"})
                    continue
                name = mint + EXTENSIONS.get(kind, ".img")
                with open(os.path.join(folder, name), "wb") as out:
                    out.write(body)
                writer.writerow({"mint": mint, "file": name, "status": "ok"})
            except requests.RequestException as e:
                writer.writerow({"mint": mint, "file": "", "status": type(e).__name__})
            if i % 500 == 0:
                f.flush()
                print(f"    images: {i}/{len(todo)}")
            time.sleep(0.05)
