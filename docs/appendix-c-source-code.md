# Appendix C: Source code and run instructions

[Back to the main page](../README.md)

Run every command from inside the chapter's folder. On some systems the command is `python3`.

| Chapter | Folder | Main files | Commands |
|---|---|---|---|
| One | [`chapter1_vault`](../chapter1_vault) | `vault.py`, `run_exhibit_a.py`, `test_vault.py`, `time_vault.py` | `python run_exhibit_a.py`<br>`python -m unittest -v test_vault`<br>`python time_vault.py` |
| Two | [`chapter2_surveillance`](../chapter2_surveillance) | `chapter2_approaches_implementation.py`, `chapter2_compare_algorithms.py`, `chapter2_Linear_Scan_Validation.py`, `test_footage.py` | `python chapter2_approaches_implementation.py`<br>`python -m unittest -v test_footage`<br>`python chapter2_compare_algorithms.py` |
| Three | [`chapter3_escape_route`](../chapter3_escape_route) | `escape_route.py`, `Chapter_3.ipynb`, `test_escape_route.py` | `python escape_route.py`<br>`python -m unittest -v test_escape_route` |
| Four | [`chapter4_maze`](../chapter4_maze) | `BFS.py`, `DFS.py`, `Dijkstra.py`, `A-star.py`, `test_maze.py`, `experiment_6_7.py` | `python BFS.py`<br>`python DFS.py`<br>`python Dijkstra.py`<br>`python A-star.py`<br>`python -m unittest -v test_maze`<br>`python experiment_6_7.py` |
| Five | [`chapter5_financial_web`](../chapter5_financial_web) | `maxflow.py`, `exhibit_e.py`, `test_maxflow.py`, `experiment.py` | `python exhibit_e.py`<br>`python -m unittest -v test_maxflow`<br>`python experiment.py` |
| Six | [`chapter6_caesar`](../chapter6_caesar) | `caesar.py`, `inputs.py`, `run_exhibit_f.py`, `test_caesar.py`, `validate_exhibit_f.py`, `experiment_8_7.py` | `python run_exhibit_f.py`<br>`python -m unittest -v test_caesar`<br>`python validate_exhibit_f.py`<br>`python experiment_8_7.py`<br>or all four: `python run_all.py` |

## Requirements

- Python 3.12 or later
- Chapter Five's tests: `networkx` (`pip install -r requirements.txt`)
- Every other chapter: the standard library only (`Chapter_3.ipynb` also needs `matplotlib`)

From the main folder, `python run_tests.py` runs every test and `python run_experiments.py` repeats every timing experiment.
