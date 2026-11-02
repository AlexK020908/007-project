"""Runs SQL on Dune and saves the whole result as a CSV file.

Dune runs the query on its own computers and charges credits for the work. The result is then
downloaded page by page, so results of any size end up in one file.
"""
import csv
import io
import os
import re
import time

import requests

API = "https://api.dune.com/api/v1"
PAGE_ROWS = 20_000
# Failures on Dune's side that cite a line of the query anyway: reading a table's shards or snapshot.
DUNE_SIDE = re.compile(r"Failed to generate splits|Error getting snapshot|Failed analyzing stored view|Internal error|"
                       r"temporarily|try again|Query exceeded|Worker|node failed|Communication|timed out", re.I)
DONE = "QUERY_STATE_COMPLETED"
FAILED = {"QUERY_STATE_FAILED", "QUERY_STATE_CANCELLED", "QUERY_STATE_EXPIRED"}


def clean(row):
    """Dune's CSV writes empty values as '<nil>'; they're left empty here."""
    return ["" if value == "<nil>" else value for value in row]


class Dune:
    def __init__(self, api_key, performance="medium"):
        if not api_key:
            raise SystemExit("DUNE_API_KEY is empty in .env. Create one at dune.com -> Settings -> API keys.")
        self.http = requests.Session()
        self.http.headers["X-Dune-Api-Key"] = api_key
        self.performance = performance

    def run_to_csv(self, sql, out_path, timeout_s=3 * 3600, tries=6):
        """Run `sql`, wait for it, and write every row to `out_path`. Returns (execution id, rows).

        A run that fails on Dune's side (a table shard it could not read, an internal error) is run
        again, up to `tries` times, a few minutes apart. An error in the SQL itself names a line and
        column; that one is raised at once, since running it again would fail the same way."""
        for attempt in range(1, tries + 1):
            try:
                return self._run_to_csv(sql, out_path, timeout_s)
            except RuntimeError as e:
                if attempt == tries or (re.search(r"line \d+:\d+", str(e)) and not DUNE_SIDE.search(str(e))):
                    raise
                wait = min(600, 120 * attempt)
                print(f"    Dune failed on its side ({str(e)[:160]}); trying again in {wait} s ({attempt} of {tries - 1})")
                time.sleep(wait)

    def cost(self, execution_id):
        """Credits Dune charged for running an execution (downloads are charged on top)."""
        try:
            return float(self._get(f"{API}/execution/{execution_id}/status").json().get("execution_cost_credits") or 0)
        except (requests.RequestException, ValueError):
            return 0.0

    def _run_to_csv(self, sql, out_path, timeout_s):
        r = self.http.post(f"{API}/sql/execute", json={"sql": sql, "performance": self.performance}, timeout=60)
        if r.status_code == 402:
            raise SystemExit("Dune refused: this would go over the plan's credits for the month.")
        r.raise_for_status()
        execution_id = r.json()["execution_id"]
        print(f"    Dune execution {execution_id} started")

        started = time.time()
        while True:
            status = self._get(f"{API}/execution/{execution_id}/status").json()
            state = status.get("state")
            if state == DONE:
                break
            if state in FAILED:
                raise RuntimeError(f"Dune execution {execution_id} ended {state}: {status.get('error')}")
            if time.time() - started > timeout_s:
                raise TimeoutError(f"Dune execution {execution_id} still running after {timeout_s} s")
            time.sleep(5)
        print(f"    finished in {time.time() - started:.0f} s, downloading")

        # Each page is parsed and rewritten, so names with line breaks or commas stay intact.
        rows = 0
        part = out_path + ".part"
        with open(part, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            offset, header_written = 0, False
            while offset is not None:
                page = self._get(
                    f"{API}/execution/{execution_id}/results/csv",
                    params={"limit": PAGE_ROWS, "offset": offset},
                )
                reader = csv.reader(io.StringIO(page.text))
                header = next(reader, None)
                if header and not header_written:
                    writer.writerow(header)
                    header_written = True
                for row in reader:
                    writer.writerow(clean(row))
                    rows += 1
                next_offset = page.headers.get("x-dune-next-offset")
                offset = int(next_offset) if next_offset else None
        os.replace(part, out_path)
        return execution_id, rows

    def _get(self, url, params=None, tries=5):
        for attempt in range(tries):
            r = self.http.get(url, params=params, timeout=300)
            if r.status_code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            r.raise_for_status()
            return r
