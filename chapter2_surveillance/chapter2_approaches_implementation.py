# Approach: Linear Scan with Iterative Greedy Approach
def linear_scan(A):
    maxLength = 0
    bestStart = -1
    bestEnd = -1

    currentLength = 0
    currentStart = -1

    for i in range(len(A)):
        if A[i] == 1:
            if currentLength == 0:
                currentStart = i

            currentLength += 1

            if currentLength > maxLength:
                maxLength = currentLength
                bestStart = currentStart
                bestEnd = i
        else:
            currentLength = 0
            currentStart = -1

    return maxLength, bestStart, bestEnd


# Approach: Divide and Conquer
def divide_and_conquer(A):
    def solve(lo, hi):
        if lo == hi:
            if A[lo] == 1:
                return (1, 1, 1, 1, lo, lo, True)
            return (1, 0, 0, 0, -1, -1, False)

        mid = (lo + hi) // 2
        L = solve(lo, mid)
        R = solve(mid + 1, hi)

        llen, lp, ls, lb, lstart, lend, la = L
        rlen, rp, rs, rb, rstart, rend, ra = R

        prefix = llen + rp if la else lp
        suffix = rlen + ls if ra else rs

        cross = ls + rp
        cs = mid - ls + 1 if cross else -1
        ce = mid + rp if cross else -1

        candidates = [
            (lb, lstart, lend),
            (rb, rstart, rend),
            (cross, cs, ce)
        ]

        best = min(candidates,
                   key=lambda x: (-x[0], x[1] if x[0] else float('inf')))

        return (llen + rlen, prefix, suffix,
                best[0], best[1], best[2], la and ra)

    if len(A) == 0:
        return (0, -1, -1)

    result = solve(0, len(A) - 1)
    return result[3], result[4], result[5]

if __name__ == "__main__":
    # Exhibit B: Camera C7 recovery log
    recovery_log = [
        1,1,1,0,1,1,1,0,1,0,0,0,0,1,0,0,1,0,1,1,0,0,1,0,0,
        0,0,1,0,1,1,0,1,0,0,0,1,0,0,1,1,1,1,1,0,1,0,1,1,0,
        0,0,1,1,1,1,1,0,1,0,0,0,1,1,0,1,0,0,1,0,0,0,0,1,0,
        1,0,0,1,0,1,1,1,1,1,1,1,1,0,0,0,1,0,1,1,1,0,0,1,0
    ]

    linear_scan_result = linear_scan(recovery_log)
    divide_and_conquer_result = divide_and_conquer(recovery_log)

    print("Linear Scan Results")
    print("Maximum length:", linear_scan_result[0])
    print("Starting index:", linear_scan_result[1])
    print("Ending index:", linear_scan_result[2])

    print("\nDivide and Conquer Results")
    print("Maximum length:", divide_and_conquer_result[0])
    print("Starting index:", divide_and_conquer_result[1])
    print("Ending index:", divide_and_conquer_result[2])
    




