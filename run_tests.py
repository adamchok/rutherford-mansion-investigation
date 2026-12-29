"""Run every chapter's unit tests, each from inside its own folder.

Usage, from the repository root:
    python run_tests.py            # all chapters
    python run_tests.py 1 6        # only Chapters One and Six
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    wanted = set(sys.argv[1:])
    results = []
    for folder in sorted(ROOT.glob("chapter[0-9]_*")):
        if wanted and folder.name[len("chapter")] not in wanted:
            continue
        if not list(folder.glob("test_*.py")):
            results.append((folder.name, "NO TESTS YET"))
            continue
        print(f"\n=== {folder.name} ===", flush=True)
        code = subprocess.call(
            [sys.executable, "-m", "unittest", "discover", "-p", "test_*.py"],
            cwd=folder)
        results.append((folder.name, "PASS" if code == 0 else "FAIL"))

    print("\nSummary")
    for name, status in results:
        print(f"  {name:<24} {status}")
    if not results:
        print("  No matching chapters.")
        return 1
    return int(any(status == "FAIL" for _, status in results))


if __name__ == "__main__":
    sys.exit(main())
