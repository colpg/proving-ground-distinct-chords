"""Replay the known control and every judged answer without touching the real Proofs/."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix="pg-chord-replay-") as tmp:
    work = Path(tmp) / "goal"
    shutil.copytree(root, work, ignore=shutil.ignore_patterns(".git", ".lake", "__pycache__", "judge_jobs.json", "*.log"))
    answers = work / "Proofs"
    answers.mkdir(exist_ok=True)
    refs = work / "reference" / "proofs"
    def judge():
        subprocess.run([sys.executable, "tools/selfcheck.py"], cwd=work, check=True)
    if any((answers / ref.name).exists() and (answers / ref.name).read_bytes() != ref.read_bytes()
           for ref in refs.glob("*.lean")):
        judge()
    for name in ("known_48.lean", "at_56.lean"):
        shutil.copyfile(refs / name, answers / name)
    judge()
