"""Run everything for Chapter Six in order: python run_all.py

Solves Exhibit F, runs the unit tests and validation checks, then runs the
Section 8.4 experiment. Each step rewrites its own files in results/.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [["run_exhibit_f.py"], ["-m", "unittest", "test_caesar"],
         ["validate_exhibit_f.py"], ["experiment_8_7.py"]]

for step in STEPS:
    print(f"\n=== python {' '.join(step)} ===", flush=True)
    if subprocess.call([sys.executable, *step], cwd=HERE) != 0:
        sys.exit(f"Stopped: {' '.join(step)} failed.")
print("\nALL DONE. The results are in the results folder.")
