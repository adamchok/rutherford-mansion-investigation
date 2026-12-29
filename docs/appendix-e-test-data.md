# Appendix E: Test data

[Back to the main page](../README.md)

| Chapter | Exhibit data | Test cases and generated inputs |
|---|---|---|
| One | In [`run_exhibit_a.py`](../chapter1_vault/run_exhibit_a.py) | [`test_vault.py`](../chapter1_vault/test_vault.py): ten published Fibonacci values, six known vault codes, and 112,896 combinations of a, b and n |
| Two | [`exhibit_b.txt`](../chapter2_surveillance/exhibit_b.txt) | Empty, all zeros, all ones, single element, equal intervals and Exhibit B; random arrays of 100, 1,000 and 10,000 elements |
| Three | [`exhibit_c.csv`](../chapter3_escape_route/exhibit_c.csv) | Dead end, isolated exit, identical endpoints and tied routes; five random graphs at each size |
| Four | [`exhibit_d.txt`](../chapter4_maze/exhibit_d.txt) | The same maze with the exit walled off; three generated mazes |
| Five | In [`exhibit_e.py`](../chapter5_financial_web/exhibit_e.py) | [`test_maxflow.py`](../chapter5_financial_web/test_maxflow.py): the greedy counterexample, boundary cases and 300 random networks (seed 2026) |
| Six | [`exhibit_f.txt`](../chapter6_caesar/exhibit_f.txt), [`cemc_frequencies.txt`](../chapter6_caesar/cemc_frequencies.txt) | [`test_caesar.py`](../chapter6_caesar/test_caesar.py): 16 tests; [`validate_exhibit_f.py`](../chapter6_caesar/validate_exhibit_f.py): 1,000 random trials at each error level (seed 7001); [`experiment_messages.csv`](../chapter6_caesar/results/experiment_messages.csv): the 600 passages of [*Persuasion*](../chapter6_caesar/persuasion.txt) used in Section 8.7 |

`exhibit_f.txt` has no newline after its last line. `.gitattributes` stops Git from changing its bytes.
