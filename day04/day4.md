# Day 4 — NumPy and Matplotlib

## Daily Summary
- Read the NumPy "absolute beginners" guide and Matplotlib quick-start tutorial covering arrays, broadcasting, vectorization, and `Figure`/`Axes` plotting.
- Installed `matplotlib` in `.venv` and updated `requirements.txt` (`pip freeze > requirements.txt`).
- Plotted $\sin(x)$, $x^2$, and the 1D Rastrigin function $f(x) = 10 + x^2 - 10\cos(2\pi x)$ on $[-5.12, 5.12]$ with titles and axis labels, saving the figure as `day04/functions.png`.
- Implemented the $500 \times 500$ pairwise Euclidean distance matrix twice: once with nested Python loops and once using NumPy broadcasting (`points[:, None, :] - points[None, :, :]`).
- Verified that both distance matrices match (`np.allclose`) and benchmarked the vectorized broadcasting version at well over 10x faster than nested loops.

## Self-Check
- **Shape of `a[:, None] - a[None, :]` for `a` of shape `(n,)`:** `(n, n)` — `a[:, None]` has shape `(n, 1)` and `a[None, :]` has shape `(1, n)`, which broadcast into an `(n, n)` pairwise difference matrix.
- **NumPy broadcasting rule:** Compare array shapes from right to left (trailing dimensions first); two dimensions are compatible if they are equal or one of them is `1` (which gets stretched to match the other). Missing leading dimensions are treated as size `1`.
- **When slicing returns a view vs. a copy:** Basic indexing/slicing (using integers, slices `start:stop:step`, or `None`/`np.newaxis`) returns a **view** sharing the underlying memory buffer, whereas advanced/fancy indexing (using integer arrays or boolean masks) returns a **copy**.