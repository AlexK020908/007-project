"""Checks Dune's copy of a wallet's trades against the blockchain itself, for a few sample days.

Dune has missed transactions before (decu's, in early October 2026). This counts the wallet's
pump.fun and PumpSwap transactions per day straight from a Solana RPC node and sets that next to
what Dune returned. The wallet's own address is named by many other people's transactions, so it
reads the wallet's volume accumulators instead: accounts that only the wallet's own trades touch.
"""
import hashlib
import os
import time
from collections import Counter
from datetime import datetime, timedelta, timezone

import requests

PUBLIC_RPC = "https://api.mainnet-beta.solana.com"
PUMP = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"
PUMPSWAP = "pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA"
ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

# ed25519, for telling a program-derived address (off the curve) from a normal key.
P = 2**255 - 19
D = (-121665 * pow(121666, P - 2, P)) % P


def b58decode(text):
    n = 0
    for ch in text:
        n = n * 58 + ALPHABET.index(ch)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return b"\0" * (len(text) - len(text.lstrip("1"))) + raw


def b58encode(raw):
    n = int.from_bytes(raw, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = ALPHABET[r] + out
    return "1" * (len(raw) - len(raw.lstrip(b"\0"))) + out


def on_curve(key):
    y = int.from_bytes(key, "little") & ((1 << 255) - 1)
    if y >= P:
        return False
    x2 = (y * y - 1) * pow(D * y * y + 1, P - 2, P) % P
    return x2 == 0 or pow(x2, (P - 1) // 2, P) == 1


def find_program_address(seeds, program):
    program_bytes = b58decode(program)
    for bump in range(255, -1, -1):
        h = hashlib.sha256(b"".join(seeds) + bytes([bump]) + program_bytes + b"ProgramDerivedAddress").digest()
        if not on_curve(h):
            return b58encode(h)
    raise ValueError("no program address found")


def volume_accumulators(wallet):
    user = b58decode(wallet).rjust(32, b"\0")
    return [find_program_address([b"user_volume_accumulator", user], program) for program in (PUMP, PUMPSWAP)]


class TooBusy(Exception):
    """The account is named by too many transactions (failed ones count) to list from the node."""


MAX_PAGES = 1500  # 1.5 million signatures; a person's accounts need a few dozen pages for the window


def rpc_signatures(rpc_url, address, since, until, max_pages=MAX_PAGES):
    """Successful transactions naming `address` from `since` to `until` (Unix s): {day: {signature}}.
    Raises TooBusy past max_pages: a wallet running a bot can have its accounts named by tens of
    thousands of failed transactions a day, which the node lists too."""
    days, before, pages, first_seen = {}, None, 0, 0
    while True:
        pages += 1
        if pages > max_pages:
            raise TooBusy(f"more than {max_pages * 1000:,} transactions name {address} since "
                          f"{datetime.fromtimestamp(since, timezone.utc):%Y-%m-%d}; most are failed ones")
        params = {"limit": 1000, **({"before": before} if before else {})}
        for attempt in range(6):
            r = requests.post(rpc_url, json={"jsonrpc": "2.0", "id": 1, "method": "getSignaturesForAddress",
                                             "params": [address, params]}, timeout=60)
            if r.status_code == 429 and attempt < 5:
                time.sleep(3 * (attempt + 1))
                continue
            r.raise_for_status()
            break
        page = r.json().get("result") or []
        for s in page:
            when = s.get("blockTime") or 0
            if since <= when < until and s.get("err") is None:
                day = datetime.fromtimestamp(when, timezone.utc).date().isoformat()
                days.setdefault(day, set()).add(s["signature"])
        if len(page) < 1000 or (page[-1].get("blockTime") or 0) < since:
            return days
        if pages == 1:
            first_seen = page[0].get("blockTime") or 0
        if pages == 5 and first_seen:  # five pages in: project the rest, stop now if past the cap
            per_page = max(1.0, (first_seen - (page[-1].get("blockTime") or 0)) / 5)
            projected = pages + ((page[-1].get("blockTime") or 0) - since) / per_page
            if projected > max_pages:
                raise TooBusy(f"about {projected * 1000:,.0f} transactions name {address} since "
                              f"{datetime.fromtimestamp(since, timezone.utc):%Y-%m-%d}; most are failed ones")
        before = page[-1]["signature"]
        time.sleep(0.3)


def verify(wallet_name, wallet, dune_trades, sample_days, rpc_url, out_path):
    """dune_trades: the wallet's trades from the trades step (build.own_trades).

    The volume accumulators are named by every buy of the wallet on pump.fun and PumpSwap, and by some
    of its sells: their transactions are a list of its buys straight from the chain. Each is looked
    for in Dune's trades by its signature, so the share Dune has is the share of the wallet's trades
    Dune carries. Dune's trades that the chain list lacks are sells that never name the accumulator,
    and are not a gap."""
    rpc_url = rpc_url or PUBLIC_RPC
    traded = sorted({t["ts"].date() for t in dune_trades})
    days = []
    if traded:
        d = traded[0]
        while d <= traded[-1]:
            days.append(d.isoformat())
            d += timedelta(days=1)
    days = days[-sample_days:]
    if not days:
        text = f"{wallet_name}: no trades from Dune to check.\n"
        missing_sample = []
    else:
        since = datetime.fromisoformat(days[0]).replace(tzinfo=timezone.utc).timestamp()
        until = datetime.fromisoformat(days[-1]).replace(tzinfo=timezone.utc).timestamp() + 86_400
        chain = {}
        try:
            for address in volume_accumulators(wallet):
                for day, sigs in rpc_signatures(rpc_url, address, since, until).items():
                    chain.setdefault(day, set()).update(sigs)
        except TooBusy as e:
            text = f"{wallet_name} ({wallet}): not checked against the chain: {e}.\n"
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text)
            return text
        dune = {}
        for t in dune_trades:
            if t["project"].startswith("pump"):
                dune.setdefault(t["ts"].date().isoformat(), set()).add(t["tx_id"])
        dune_all = set().union(*dune.values()) if dune else set()
        lines = [f"{wallet_name} ({wallet}): its pump.fun and PumpSwap transactions that name its volume accumulators (every buy, some sells)",
                 "day         chain  in_dune  share  dune_only"]
        missing_sample, total_chain, total_have, low = [], 0, 0, []
        for day in days:
            c = chain.get(day, set())
            have = len(c & dune_all)
            only = len(dune.get(day, set()) - set().union(*chain.values()) if chain else dune.get(day, set()))
            share = f"{have / len(c):.0%}" if c else "-"
            lines.append(f"{day}  {len(c):5}  {have:7}  {share:>5}  {only:9}")
            total_chain += len(c)
            total_have += have
            if len(c) >= 20 and have < 0.95 * len(c):
                low.append(day)
            missing_sample += sorted(c - dune_all)[:5]
        lines.append(f"total      {total_chain:6}  {total_have:7}  {total_have / total_chain:.1%}" if total_chain else "total: no transactions on the chain")
        lines.append(f"days under 95% (of days with 20+ on the chain): {len(low)}" + (f": {', '.join(low)}" if low else ""))
        lines.append("share: of the transactions the chain shows, the ones Dune has. Below ~95% means Dune is missing trades that day.")
        lines.append("missing, a few per day: " + " ".join(missing_sample[:200]))
        text = "\n".join(lines) + "\n"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return "\n".join(text.splitlines()[-5:-1])
