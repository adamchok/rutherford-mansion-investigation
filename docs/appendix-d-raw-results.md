# Appendix D: Raw experimental results

[Back to the main page](../README.md)

| Chapter | Raw results | Environment | Random seeds |
|---|---|---|---|
| One | [`timing_main_raw.csv`](../chapter1_vault/results/timing_main_raw.csv), [`timing_large_raw.csv`](../chapter1_vault/results/timing_large_raw.csv) | Intel Core Ultra 5 225H, 32 GB RAM, Windows 11, Python 3.14.3 | None; the inputs are fixed |
| Two | *To be added* | *To be added* | *To be added* |
| Three | *To be added* | *To be added* | 7001–7005 |
| Four | *To be added* | *To be added* | 11, 22 and 33 |
| Five | [Medians recorded in the Colab notebook](../chapter5_financial_web/results/colab_recorded_medians.csv); every repetition *to be added* | Google Colab, Linux, Python 3.13.18, networkx 3.7 | 5250, 6000 and 9000 |
| Six | [`exhibit_f_scores.csv`](../chapter6_caesar/results/exhibit_f_scores.csv), [`validation.txt`](../chapter6_caesar/results/validation.txt)<br>Section 8.7: [`experiment_raw.csv`](../chapter6_caesar/results/experiment_raw.csv), [`experiment_summary.csv`](../chapter6_caesar/results/experiment_summary.csv), [`experiment_messages.csv`](../chapter6_caesar/results/experiment_messages.csv) | Same laptop as Chapter One: [`environment.txt`](../chapter6_caesar/results/environment.txt), [`experiment_environment.txt`](../chapter6_caesar/results/experiment_environment.txt) | 7001 |

## Chapter One

Median of 7 runs, in microseconds. Every result was correct.

| m | Approach A: recursion | Approach B: loop |
|---:|---:|---:|
| 10 | 4.236 | 0.1784 |
| 20 | 556.8 | 0.3405 |
| 30 | 67,012 | 0.4615 |

Larger runs of the six-digit version, `vault_code(13, 11, n)`:

| n | Median (µs) | Code |
|---:|---:|---|
| 10,000 | 468.6 | 886875 |
| 100,000 | 4,600.4 | 946875 |
| 1,000,000 | 46,539.2 | 546875 |
