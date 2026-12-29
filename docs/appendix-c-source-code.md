# Appendix C: Source code and run instructions

[Back to the main page](../README.md)

Run every command from inside the chapter's folder. On some systems the command is `python3`.

| Chapter | Folder | Main files | Commands |
|---|---|---|---|
| One | [`chapter1_vault`](../chapter1_vault) | `vault.py`, `run_exhibit_a.py`, `test_vault.py`, `time_vault.py` | `python run_exhibit_a.py`<br>`python -m unittest -v test_vault`<br>`python time_vault.py` |
| Two | [`chapter2_surveillance`](../chapter2_surveillance) | *To be added* | *To be added* |
| Three | [`chapter3_escape_route`](../chapter3_escape_route) | *To be added* | *To be added* |
| Four | [`chapter4_maze`](../chapter4_maze) | *To be added* | *To be added* |
| Five | [`chapter5_financial_web`](../chapter5_financial_web) | `maxflow.py`, `exhibit_e.py`, `test_maxflow.py`, `experiment.py` | `python exhibit_e.py`<br>`python -m unittest -v test_maxflow`<br>`python experiment.py` |
| Six | [`chapter6_caesar`](../chapter6_caesar) | `caesar.py`, `inputs.py`, `run_exhibit_f.py`, `test_caesar.py`, `validate_exhibit_f.py`, `experiment_8_7.py` | `python run_exhibit_f.py`<br>`python -m unittest -v test_caesar`<br>`python validate_exhibit_f.py`<br>`python experiment_8_7.py`<br>or all four: `python run_all.py` |

## Requirements

- Python 3.12 or later
- Chapter Five's tests: `networkx` (`pip install -r requirements.txt`)
- Chapters One and Six: the standard library only

To run every available test at once, use `python run_tests.py` from the repository root.

## Still to be added

- Code for Chapters Two, Three and Four
