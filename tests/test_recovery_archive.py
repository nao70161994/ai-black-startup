"""Exercise the read-only archive and save recovery invariants."""
import subprocess
from pathlib import Path


def test_recovery_archive():
    root = Path(__file__).resolve().parents[1]
    subprocess.run(["node", "tests/recovery_archive_check.js"], cwd=root, check=True)
