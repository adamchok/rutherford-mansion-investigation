<div align="center">

# The Rutherford Mansion Investigation

**Six exhibits. Six algorithms. One case that should not get ahead of its evidence.**

[![tests](https://github.com/adamchok/rutherford-mansion-investigation/actions/workflows/tests.yml/badge.svg)](https://github.com/adamchok/rutherford-mansion-investigation/actions/workflows/tests.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)
![Course](https://img.shields.io/badge/WOA7001-Advanced%20Algorithms-555)

[Results](#results-at-a-glance) · [Quick start](#quick-start) · [Chapters](#chapters) · [Report appendices](#report-appendices) · [Team](#team)

</div>

---

Victor Rutherford is found dead in his mansion at 10:30 p.m. He leaves behind a locked vault, a damaged
recording, a hidden passage, a cellar maze, a web of share transfers and an encrypted note. Detective Eleanor
Watts wants answers that another investigator can reproduce.

This repository holds the source code, raw results and test data for Group 3's WOA7001 Advanced Algorithms
report. Each chapter turns one exhibit into an algorithmic problem, compares at least two approaches, and
checks the chosen one. The full premise is in [the case brief](docs/case-brief.md).

## Results at a glance

| Chapter | Question | Selected approach | Compared with | Answer |
|---|---|---|---|---|
| [One: Vault](chapter1_vault) | What is the six-digit code? | Bottom-up dynamic programming | Plain recursion | **140535** * |
| [Two: Footage](chapter2_surveillance) | What is the longest usable recording? | Greedy linear scan | Divide and conquer | **8 seconds**, from 22:15:20 |
| [Three: Escape](chapter3_escape_route) | Is the hurried route the fastest? | Dijkstra | Bellman–Ford | **No**: 18 s against 9 s |
| [Four: Maze](chapter4_maze) | What is the shortest way out? | Breadth-first search | Depth-first search | **98 moves** |
| [Five: Transfers](chapter5_financial_web) | How much can reach Lucas Reed? | Edmonds–Karp | Greedy path filling | **20 units** |
| [Six: Note](chapter6_caesar) | What does the note say? | Brute force with chi-squared scoring | Most-frequent letter | **Shift 5** |

\* Assumes that "the tenth mechanism" means F(10). If it means F(9), the code is 705058.

## How the exhibits connect

<p align="center">
  <img src="docs/images/exhibits.svg" width="100%" alt="The vault in Exhibit A leads to the maze in D and the transfers in E. The footage in B raises the escape routes in C, whose western branch leads to D. The note in F was found near the route in D. B, C, E and F feed the final deduction.">
</p>

## Quick start

```bash
git clone https://github.com/adamchok/rutherford-mansion-investigation.git
cd rutherford-mansion-investigation
pip install -r requirements.txt    # only Chapter Five needs a package
python run_tests.py                # all 56 unit tests
```

Then solve an exhibit. **Run each script from inside its own folder:**

```bash
cd chapter1_vault
python run_exhibit_a.py
```

```text
a = 6 + 7 = 13
b = 5 + 6 = 11
F(13) = 233, F(11) = 89, F(10) = 55
Product = 1140535
Vault code = 140535
If the tenth mechanism means F(9) = 34: 705058
```

## Chapters

| Chapter | Code | Tests | Raw results |
|---|---|---:|---|
| [One](chapter1_vault) | `vault.py`, `run_exhibit_a.py`, `time_vault.py` | 11 | [`results/`](chapter1_vault/results) |
| [Two](chapter2_surveillance) | `chapter2_approaches_implementation.py`, `chapter2_compare_algorithms.py` | 3 | [`results/`](chapter2_surveillance/results) |
| [Three](chapter3_escape_route) | `escape_route.py`, `Chapter_3.ipynb` | 5 | [`results/`](chapter3_escape_route/results) |
| [Four](chapter4_maze) | `BFS.py`, `DFS.py`, `Dijkstra.py`, `A-star.py`, `experiment_6_7.py` | 9 | [`results/`](chapter4_maze/results) |
| [Five](chapter5_financial_web) | `maxflow.py`, `exhibit_e.py`, `experiment.py` | 12 | [`results/`](chapter5_financial_web/results) |
| [Six](chapter6_caesar) | `caesar.py`, `inputs.py`, `run_exhibit_f.py`, `validate_exhibit_f.py`, `experiment_8_7.py` | 16 | [`results/`](chapter6_caesar/results) |

To change a chapter, follow [CONTRIBUTING.md](CONTRIBUTING.md).

## Project structure

```text
rutherford-mansion-investigation/
├── README.md
├── CONTRIBUTING.md             how to add or update a chapter
├── requirements.txt
├── run_tests.py                runs every chapter's tests
├── run_experiments.py          repeats every timing experiment
├── docs/
│   ├── case-brief.md           the story and the six questions
│   ├── images/
│   ├── appendix-c-source-code.md
│   ├── appendix-d-raw-results.md
│   └── appendix-e-test-data.md
├── chapter1_vault/             Exhibit A
├── chapter2_surveillance/      Exhibit B
├── chapter3_escape_route/      Exhibit C
├── chapter4_maze/              Exhibit D
├── chapter5_financial_web/     Exhibit E
└── chapter6_caesar/            Exhibit F
```

Every chapter folder has its own README with the problem, the method, the commands and the expected output.

## Report appendices

| Appendix | What it covers |
|---|---|
| [C: Source code](docs/appendix-c-source-code.md) | Files and exact run commands for each chapter |
| [D: Raw results](docs/appendix-d-raw-results.md) | Timings, environments and random seeds |
| [E: Test data](docs/appendix-e-test-data.md) | Exhibit data, test cases and generated inputs |

## Reproducibility

- **Answers and tests are deterministic.** Random inputs use fixed seeds, listed in [Appendix D](docs/appendix-d-raw-results.md).
- **Timings are not.** All six experiments ran on one laptop: Intel Core Ultra 5 225H, 32 GB RAM, Windows 11, Python 3.14.3. Yours will differ.
- **To repeat them,** use `python run_experiments.py`. It overwrites the timings in every `results/` folder.

## Team

| Member | Chapters |
|---|---|
| Chok Qi Yang | One and Six |
| How Khai Chuin | Two |
| Clement Foong Wen Kai | Three |
| Sanidhya Bhagat | Four |
| Lim Jia Chean | Five |

## Acknowledgements

- The story and exhibits come from the WOA7001 group project brief, Universiti Malaya. The brief itself is not redistributed here.
- Published Fibonacci values: N. J. A. Sloane, [OEIS A000045](https://oeis.org/A000045/b000045.txt).
- English letter frequencies: [CEMC, University of Waterloo (2022)](https://cemc.uwaterloo.ca/sites/default/files/documents/2024/Grade6_20220330_Cryptography.html).
- Test messages for Chapter Six: Jane Austen, *Persuasion* (1818), from [Project Gutenberg](https://www.gutenberg.org/ebooks/105); in the public domain in the United States.
- AI assistance: Claude wrote the code for Chapter One, the timing experiments for Chapters Four and Six and some of the tests, and helped to organise and document this repository. The report's Appendix A holds the group's AI use log.

This is assessed coursework. Please do not submit it, or parts of it, as your own.
