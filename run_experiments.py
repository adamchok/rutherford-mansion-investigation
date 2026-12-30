"""Repeat the timing experiments on this computer.

Usage, from the repository root:
    python run_experiments.py            # every chapter
    python run_experiments.py 2 3 4 5    # only these chapters

Each experiment rewrites the timings in its chapter's results folder. The
machine is recorded beside them in experiment_environment.txt. Chapter Five
takes a few minutes, and the others take seconds.
"""
import os
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = {
    "1": ("chapter1_vault", "time_vault.py"),
    "2": ("chapter2_surveillance", "chapter2_compare_algorithms.py"),
    "3": ("chapter3_escape_route", "escape_route.py"),
    "4": ("chapter4_maze", "experiment_6_7.py"),
    "5": ("chapter5_financial_web", "experiment.py"),
    "6": ("chapter6_caesar", "experiment_8_7.py"),
}
OWN_RECORD = {"1", "6"}      # these scripts already save the environment


def main():
    env = dict(os.environ, PYTHONUTF8="1")
    for number in sys.argv[1:] or sorted(SCRIPTS):
        folder, script = SCRIPTS[number]
        print(f"\n=== Chapter {number}: {script} ===", flush=True)
        (ROOT / folder / "results").mkdir(exist_ok=True)
        if subprocess.call([sys.executable, script], cwd=ROOT / folder, env=env) != 0:
            return f"Stopped: {script} failed."
        if number not in OWN_RECORD:
            (ROOT / folder / "results" / "experiment_environment.txt").write_text(
                f"Script: {script}\n"
                f"Python {platform.python_version()} ({platform.python_implementation()})\n"
                f"Platform: {platform.platform()}\n"
                f"Processor: {platform.processor() or 'not reported'}\n"
                f"Logical CPUs: {os.cpu_count()}\n", encoding="utf-8")
    print("\nALL DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
