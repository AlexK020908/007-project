"""Integration test: the real demo, end to end, on the sample wallet shipped in data/sample, with the
scripted stand-in for Claude (no key, no cost), writing into a temporary data and results folder."""
import glob, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_the_demo_turns_the_sample_wallet_into_a_scored_playbook(tmp_path):
    env = {**os.environ, "TRADER_DATA_DIR": str(tmp_path / "data"), "TRADER_RESULTS_DIR": str(tmp_path / "results"),
           "PYTHONIOENCODING": "utf-8", "PYTHONPATH": os.path.join(ROOT, "src")}
    proc = subprocess.run([sys.executable, os.path.join(ROOT, "demo", "app.py"), "--sample", "--fake"], cwd=ROOT, env=env,
                          capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    assert proc.returncode == 0, proc.stdout[-2000:] + proc.stderr[-2000:]
    assert "The playbook, scored on" in proc.stdout and "a score of" in proc.stdout and "one pick per moment" in proc.stdout
    # The baseline and the playbook landed in the temporary results folder, not in the repository's.
    assert os.path.exists(tmp_path / "results" / "tried" / "baseline.json")
    books = glob.glob(str(tmp_path / "results" / "tried" / "fake-*" / "playbook.json"))
    assert len(books) == 1
    held = json.load(open(books[0], encoding="utf-8"))["scores"]["holdout"]
    assert held["buys"] > 0 and 0 <= held["playbook"]["precision"] <= 1
    # Then the real held-out buys behind the signs, with Solscan links, also written next to the playbook.
    assert "What the signs caught" in proc.stdout and "https://solscan.io/block/" in proc.stdout
    assert os.path.exists(os.path.join(os.path.dirname(books[0]), "examples.md"))


def test_the_demo_refuses_a_bad_address_with_a_clear_message():
    proc = subprocess.run([sys.executable, os.path.join(ROOT, "demo", "app.py"), "--address", "not-an-address", "--fake"],
                          cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120,
                          env={**os.environ, "PYTHONPATH": os.path.join(ROOT, "src")})
    assert proc.returncode != 0 and "is not a Solana address" in proc.stdout + proc.stderr
