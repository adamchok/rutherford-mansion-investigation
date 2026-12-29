"""Chapter One, The Complex Vault (Exhibit A).

Functions only: no printing and no file reading, so that the exhibit
script, the tests and the timing script can all import this file.
"""

MOD = 10**6    # keeps the last six digits


def fib_recursive(m):
    """Approach A: return F(m) by plain recursion.

    Exact integers, no mod 10**6. Raises ValueError if m is negative.
    """
    if m < 0:                    # checked once, before the recursion starts
        raise ValueError("m must be 0 or more")
    return _recurse(m)


def _recurse(m):
    """The card's rule, for m >= 0."""
    if m <= 1:
        return m                 # seeds: F(0) = 0, F(1) = 1
    return _recurse(m - 1) + _recurse(m - 2)


def fib_loop(m):
    """Approach B: return F(m) with a bottom-up loop.

    Exact integers, no mod 10**6. Raises ValueError if m is negative.
    """
    if m < 0:
        raise ValueError("m must be 0 or more")
    if m == 0:
        return 0                 # seed F(0); the loop below starts from F(1)
    prev, curr = 0, 1            # F(0) and F(1)
    for i in range(2, m + 1):    # repeats m - 1 times
        prev, curr = curr, prev + curr
    return curr


def vault_code(a, b, n):
    """Return the six-digit code as a string (Figure 3.1).

    a, b: day plus month of each birthday, from 2 to 43.
    n: mechanism count, 0 or more.
    Raises ValueError if an input is outside its range. Only the range is
    checked: an impossible date such as 31 February (33) is not detected.
    """
    if not (2 <= a <= 43 and 2 <= b <= 43):
        raise ValueError("a and b must be from 2 to 43")
    if n < 0:
        raise ValueError("n must be 0 or more")

    M = max(a, b, n)                            # Fig 3.1 line 1
    prev, curr = 0, 1                           # line 2: F(0) and F(1)
    if n <= 1:                                  # line 3: seeds
        fn = n
    for i in range(2, M + 1):                   # line 4
        new = (prev + curr) % MOD               # line 5
        prev, curr = curr, new                  # line 6
        if i == a:                              # line 7
            fa = curr
        if i == b:                              # line 8
            fb = curr
        if i == n:                              # line 9
            fn = curr
    code = (fa * fb * fn) % MOD                 # line 10
    return f"{code:06d}"                        # line 11: add zeros at the front
