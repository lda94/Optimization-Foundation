# Day 2 — Data Structures & Functions

## Daily Summary
- Read Python Tutorial sections 4.7–4.8 and 5.1–5.6 covering function arguments, `lambda`, lists, tuples, sets, dictionaries, and comprehensions.
- Implemented `word_freq`, `top_k`, `unique_keep_order`, `even_squares`, and `word_lengths` in `day02/Day2.py`.
- Used `sorted(counts.keys(), key=lambda x: counts[x], reverse=True)` to rank unique items by frequency and handle ties safely.
- Combined a `set` for $O(1)$ lookup with a `list` to preserve insertion order when removing duplicates.
- Verified edge cases (empty inputs, `k <= 0`, frequency ties, and a multi-sentence article paragraph) using `assert` tests.

## Self-Check
- **Choosing structures:** `list` (ordered, mutable), `tuple` (ordered, immutable/hashable), `set` (unique items, fast membership), `dict` (key-value lookup).
- **Mutable defaults (`def f(x=[])`):** Created once when the function is defined and shared across calls; default to `None` instead.
- **`in` lookup speed:** `x in my_set` is $O(1)$ via hashing, while `x in my_list` is $O(n)$ linear scan.