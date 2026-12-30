# Comparison within Divide and Conquer and linear search with different input sizes
import csv
import os
import random
import statistics
import time

from chapter2_approaches_implementation import linear_scan, divide_and_conquer

random.seed(35)

sizes = [100, 1000, 10000]

# Both algorithms are timed on the same input for each size
inputs = {n: [random.randint(0, 1) for _ in range(n)] for n in sizes}

algorithms = [
    ("linear_scan", linear_scan),
    ("divide_and_conquer", divide_and_conquer)
]

# Rows to save to the CSV file, starting with the header
csv_rows = [["algorithm"] + [f"{n}(ms)" for n in sizes]]
raw_rows = [["algorithm", "n", "run", "ms_per_call"]]    # every timed run

# Header row
header = f"{'':<20}"
for n in sizes:
    header += f"{str(n) + '(ms)':>14}"
print(header)

# One row per algorithm
for name, algorithm in algorithms:
    row = f"{name:<20}"
    csv_row = [name]

    for n in sizes:
        A = inputs[n]
        times = []

        for run in range(1, 6):
            start = time.perf_counter()

            for _ in range(100):
                algorithm(A)

            end = time.perf_counter()
            times.append((end - start) / 100 * 1_000)
            raw_rows.append([name, n, run, f"{times[-1]:.6f}"])

        median_time = statistics.median(times)
        row += f"{median_time:>14.4f}"
        csv_row.append(round(median_time, 4))

    print(row)
    csv_rows.append(csv_row)

# Save the results
os.makedirs("results", exist_ok=True)
for filename, rows in [("results.csv", csv_rows), ("raw_timings.csv", raw_rows)]:
    with open(os.path.join("results", filename), "w", newline="") as file:
        csv.writer(file, lineterminator="\n").writerows(rows)

print("\nResults saved to the results folder")
