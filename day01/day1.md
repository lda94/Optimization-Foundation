# Day 1 — Python Setup & Basics

## Daily Summary
- Set up Python, VS Code, and a local Git repository linked to GitHub for the 60-day plan.
- Practiced core data types (`int`, `float`, `str`, `bool`), lists, and strings, along with control flow (`if`/`elif`/`else`, `for`, `while`).
- Implemented `fizzbuzz`, `is_prime`, `primes_up_to`, and `digit_sum` in `day01.py`.
- Learned key Python gotchas: `range(start, stop)` excludes `stop`, `/` always returns a `float` (use `//` for integer division), and avoid naming variables after built-ins like `sum`.
- Used `assert` tests inside `if __name__ == "__main__":` to verify both normal inputs and edge cases (such as `0`, negatives, and perfect squares).

## Self-Check
- **`range(2, 10, 3)`:** Produces `2, 5, 8`.
- **Why `0.1 + 0.2 == 0.3` is `False`:** Binary floating-point numbers cannot represent `0.1` and `0.2` exactly, leaving a tiny rounding error (`0.30000000000000004`).
- **`if __name__ == "__main__":`:** Runs the block only when the file is executed directly, not when it is imported as a module.