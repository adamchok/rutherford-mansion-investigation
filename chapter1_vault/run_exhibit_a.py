"""Work out the vault code for Exhibit A and print each step.

Run from this folder:
    python run_exhibit_a.py
"""

from vault import fib_loop, vault_code

ANNA = (6, 7)           # 6 July (day, month); the birth year is not used
JOHN = (5, 6)           # 5 June
MECHANISM_COUNT = 10    # assumption: "the tenth mechanism" means F(10)


def main():
    a = sum(ANNA)
    b = sum(JOHN)
    n = MECHANISM_COUNT
    print(f"a = {ANNA[0]} + {ANNA[1]} = {a}")
    print(f"b = {JOHN[0]} + {JOHN[1]} = {b}")
    print(f"F({a}) = {fib_loop(a)}, F({b}) = {fib_loop(b)}, F({n}) = {fib_loop(n)}")
    print(f"Product = {fib_loop(a) * fib_loop(b) * fib_loop(n)}")
    print(f"Vault code = {vault_code(a, b, n)}")
    print(f"If the tenth mechanism means F(9) = {fib_loop(9)}: {vault_code(a, b, 9)}")


if __name__ == "__main__":
    main()
