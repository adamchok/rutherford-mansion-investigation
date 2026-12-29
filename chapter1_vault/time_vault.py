"""Section 3.7 timing experiment for vault.py.

Run from this folder:
    python time_vault.py

Main experiment: fib_recursive (A) against fib_loop (B) at m = 10, 20, 30.
Both use exact integers, with no mod.
Appendix experiment: vault_code, which uses mod, at n = 10**4, 10**5, 10**6.
Its codes are checked against exact integers, outside the timing.
There is no random input, so no seed is needed.
Times are in microseconds (us) per call, including the timing loop itself.

Writes timing_main_raw.csv, timing_large_raw.csv and timing_environment.txt
to the results folder. Python 3, standard library only.
"""

import csv
import os
import platform
import statistics
import time

from vault import MOD, fib_loop, fib_recursive, vault_code

SIZES = (10, 20, 30)
LARGE_SIZES = (10**4, 10**5, 10**6)
REPEATS = 7
TARGET_SECONDS = 0.05    # each timed run lasts about this long, or longer

# From the OEIS table for A000045, not calculated by vault.py.
# https://oeis.org/A000045/b000045.txt
OEIS = {10: 55, 20: 6765, 30: 832040}

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def time_batch(function, args, calls):
    """Time `calls` calls together. Return (total seconds, last result)."""
    start = time.perf_counter()
    for _ in range(calls):
        value = function(*args)
    return time.perf_counter() - start, value


def choose_calls(function, args):
    """Double the batch size until one batch lasts long enough."""
    calls = 1
    while time_batch(function, args, calls)[0] < TARGET_SECONDS:
        calls *= 2
    return calls


def write_csv(name, header, rows):
    with open(os.path.join(RESULTS, name), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    os.makedirs(RESULTS, exist_ok=True)

    print("Main experiment: F(m) alone, exact integers")
    rows, medians = [], {}
    for m in SIZES:
        plan = [(name, function, choose_calls(function, (m,)))
                for name, function in (("A", fib_recursive), ("B", fib_loop))]
        times = {"A": [], "B": []}
        correct = {"A": 0, "B": 0}
        for repeat in range(1, REPEATS + 1):    # A and B take turns
            for name, function, calls in plan:
                seconds, value = time_batch(function, (m,), calls)
                us = seconds * 1e6 / calls
                ok = value == OEIS[m]
                times[name].append(us)
                correct[name] += ok
                rows.append((m, name, repeat, calls, us, value, ok))
        for name, _, calls in plan:
            medians[name, m] = statistics.median(times[name])
            print(f"  m={m} {name}: median {medians[name, m]:.4f} us, "
                  f"min {min(times[name]):.4f}, max {max(times[name]):.4f}, "
                  f"{calls} calls per run, correct {correct[name]}/{REPEATS}")
    for name in "AB":
        for small, large in ((10, 20), (20, 30)):    # unrounded medians
            ratio = medians[name, large] / medians[name, small]
            print(f"  {name}: m={small} to {large}, {ratio:.2f} times slower")
    write_csv("timing_main_raw.csv",
              ["m", "approach", "repeat", "calls_in_run", "us_per_call",
               "value", "correct"], rows)

    print("Appendix experiment: vault_code(13, 11, n), with mod")
    rows = []
    for n in LARGE_SIZES:
        # Not timed: exact integers, with mod used only once, at the end.
        exact = fib_loop(13) * fib_loop(11) * fib_loop(n) % MOD
        expected = f"{exact:06d}"
        calls = choose_calls(vault_code, (13, 11, n))
        times, correct = [], 0
        for repeat in range(1, REPEATS + 1):
            seconds, code = time_batch(vault_code, (13, 11, n), calls)
            ok = code == expected
            times.append(seconds * 1e6 / calls)
            correct += ok
            rows.append((n, repeat, calls, times[-1], code, ok))
        median = statistics.median(times)
        speed = (n - 1) / median    # steps per us = million steps per second
        print(f"  n={n}: median {median:.1f} us, code {code}, "
              f"correct {correct}/{REPEATS}, "
              f"{speed:.1f} million steps per second")
    write_csv("timing_large_raw.csv",
              ["n", "repeat", "calls_in_run", "us_per_call", "code", "correct"], rows)

    environment = (f"Python {platform.python_version()} "
                   f"({platform.python_implementation()})\n"
                   f"{platform.platform()}\n"
                   f"Timer: time.perf_counter\n")
    print(environment, end="")
    with open(os.path.join(RESULTS, "timing_environment.txt"), "w") as f:
        f.write(environment)


if __name__ == "__main__":
    main()
