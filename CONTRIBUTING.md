# Adding or updating a chapter

Each chapter lives in one self-contained folder, so it can be run and marked on its own.

## Checklist

1. Put your files in your chapter's folder. Keep the names your report uses.
2. Make sure the code runs **from inside that folder**, using relative paths.
3. Name test files `test_*.py`, so that `run_tests.py` finds them.
4. Save the raw timings behind your report's tables in `results/`. Include every repetition, not only the medians.
5. Record the environment: processor, memory, operating system, and Python and package versions.
6. State the random seeds.
7. Update the chapter's `README.md`, the status table in the main `README.md`, and the pages in `docs/`.
8. Add any package you need to `requirements.txt`.

## Expected layout

```text
chapterN_name/
├── README.md          problem, method, commands, expected output
├── <algorithm>.py     the algorithms only: no printing, no file reading
├── <run script>.py    solves the exhibit
├── test_<name>.py     unit tests
├── <experiment>.py    timing experiment
├── <exhibit data>
└── results/           raw timings and environment
```

## Before you push

```bash
python run_tests.py
```

Commit the code that produced the numbers in the report. If you change the code afterwards, run the
experiment again and update the report's table too.
