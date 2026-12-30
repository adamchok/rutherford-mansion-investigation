from chapter2_approaches_implementation import linear_scan

# Validation of Linear Scan with Iterative Greedy Approach
def test_linear_scan():

    test_cases = [
        # Empty array
        ([], (0, -1, -1)),

        # All corrupted footage
        ([0, 0, 0], (0, -1, -1)),

        # All usable footage
        ([1, 1, 1], (3, 0, 2)),

        # Single usable element
        ([1], (1, 0, 0)),

        # Multiple intervals with equal maximum length
        ([1, 1, 0, 1, 1], (2, 0, 1))
    ]

    for A, expected in test_cases:
        actual = linear_scan(A)

        assert actual == expected, (
            f"Test failed for {A}: "
            f"expected {expected}, got {actual}"
        )

    print("All validation tests passed!")

test_linear_scan()
