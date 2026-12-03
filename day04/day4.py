import time
import numpy as np
import matplotlib.pyplot as plt


def rastrigin_1d(x: np.ndarray) -> np.ndarray:
    # f(x) = 10 + x^2 - 10 * cos(2 * pi * x)
    return 10 + x ** 2 - 10 * np.cos(2 * np.pi * x)


def plot_functions(save_path: str = "day04/functions.png") -> None:
    # 1. Create an array x over [-5.12, 5.12] (e.g., np.linspace(-5.12, 5.12, 500))
    x_axis = np.linspace(-5.12, 5.12, 500)
    # 2. Compute y_sin = np.sin(x), y_sq = x ** 2, and y_rast = rastrigin_1d(x)
    y_sin = np.sin(x_axis)
    y_sq = x_axis ** 2
    y_rast = rastrigin_1d(x_axis)
    # 3. Create subplots (e.g., fig, axes = plt.subplots(1, 3, figsize=(15, 4)))
    fig, axes = plt.subplots(1, 3, figsize=(15,4))
    # 4. Plot each function on its own Axes with title, xlabel, and ylabel
    axes[0].plot(x_axis, y_sin)
    axes[0].set_title("sin(x)")
    axes[0].set_xlabel("x")
    axes[0].set_ylabel("f(x)")

    axes[1].plot(x_axis, y_sq)
    axes[1].set_title("x^2")
    axes[1].set_xlabel("x")
    axes[1].set_ylabel("f(x)")

    axes[2].plot(x_axis, y_rast)
    axes[2].set_title("1D Rastrigin")
    axes[2].set_xlabel("x")
    axes[2].set_ylabel("f(x)")
    # 5. Call plt.tight_layout() and fig.savefig(save_path, dpi=150)
    plt.tight_layout()
    fig.savefig(save_path, dpi=150)


def pairwise_dist_loops(points: np.ndarray) -> np.ndarray:
    # points has shape (n, 2)
    # Return an (n, n) matrix where entry [i, j] is the Euclidean distance between points[i] and points[j]
    n = points.shape[0]
    dist = np.zeros((n, n), dtype=float)

    for i in range(n):
        for j in range(n):
            dx = points[i, 0] - points[j, 0]
            dy = points[i, 1] - points[j, 1]
            dist[i, j] = np.sqrt(dx ** 2 + dy ** 2)

    return dist


def pairwise_dist_broadcast(points: np.ndarray) -> np.ndarray:
    # Use broadcasting: diff = points[:, None, :] - points[None, :, :]
    # Square the differences, sum along the last axis (axis=-1), and take np.sqrt(...)
    diff = points[:, None, :] - points[None, :, :]
    dist = np.sqrt(np.sum(diff ** 2, axis = -1))
    return dist


if __name__ == "__main__":
    # Part 1: Generate and save the plots
    plot_functions()
    print("Saved day04/functions.png")

    # Part 2: Benchmark pairwise Euclidean distance on 500 random 2D points
    rng = np.random.default_rng(42)
    pts = rng.random((500, 2))

    t0 = time.perf_counter()
    d_loop = pairwise_dist_loops(pts)
    t_loop = time.perf_counter() - t0

    t0 = time.perf_counter()
    d_vec = pairwise_dist_broadcast(pts)
    t_vec = time.perf_counter() - t0

    assert np.allclose(d_loop, d_vec), "Distance matrices do not match!"
    speedup = t_loop / t_vec
    print(f"Loops time:      {t_loop:.4f}s")
    print(f"Broadcast time:  {t_vec:.6f}s")
    print(f"Speedup:         {speedup:.1f}x")
    assert speedup >= 10.0, f"Expected >= 10x speedup, got {speedup:.1f}x"
    print("All checks passed!")