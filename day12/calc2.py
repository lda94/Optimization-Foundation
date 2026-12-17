import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------------------------
# Functions from Day 11 / Day 12
# ---------------------------------------------------------------------------
def rosenbrock(x: np.ndarray) -> float:
    """2D Rosenbrock function: f(x, y) = (1 - x)^2 + 100 * (y - x^2)^2."""
    x0, x1 = x[0], x[1]
    return float((1.0 - x0) ** 2 + 100.0 * (x1 - x0 ** 2) ** 2)


def rosenbrock_grad(x: np.ndarray) -> np.ndarray:
    """Analytic gradient of the 2D Rosenbrock function."""
    x0, x1 = x[0], x[1]
    df_dx = -2.0 * (1.0 - x0) - 400.0 * x0 * (x1 - x0 ** 2)
    df_dy = 200.0 * (x1 - x0 ** 2)
    return np.array([df_dx, df_dy], dtype=float)


# ---------------------------------------------------------------------------
# 1. Hessian of Rosenbrock (analytic + numerical verification)
# ---------------------------------------------------------------------------
def rosenbrock_hessian_analytic(x: np.ndarray) -> np.ndarray:
    """Hand-derived 2x2 Hessian of Rosenbrock at x = [x0, x1]."""
    x0, x1 = x[0], x[1]
    # TODO: replace with your hand-derived partial derivatives
    d2f_dx2 = 1200.0 * x0**2 - 400.0 * x1 + 2.0
    d2f_dxdy = -400.0 * x0
    d2f_dy2 = 200.0
    return np.array([[d2f_dx2, d2f_dxdy], [d2f_dxdy, d2f_dy2]], dtype=float)


def numeric_hessian(grad_f, x: np.ndarray, h: float = 1e-6) -> np.ndarray:
    """Numerical Hessian via central differences of the gradient."""
    n = x.size
    H = np.zeros((n, n), dtype=float)
    for j in range(n):
        e_j = np.zeros(n, dtype=float)
        e_j[j] = h
        H[:, j] = (grad_f(x + e_j) - grad_f(x - e_j)) / (2.0 * h)
    return H


# ---------------------------------------------------------------------------
# 2. 2nd-Order Taylor Approximation near (1, 1)
# ---------------------------------------------------------------------------
def compare_taylor_approx(distances=(0.01, 0.1, 0.5)) -> None:
    """Compare f(x0 + d) vs. 2nd-order Taylor approximation around (1, 1)."""
    x0 = np.array([1.0, 1.0])
    f0 = rosenbrock(x0)
    g0 = rosenbrock_grad(x0)
    H0 = rosenbrock_hessian_analytic(x0)

    direction = np.array([1.0, 1.0]) / np.sqrt(2.0)  # unit direction
    print("\n--- 2nd-Order Taylor Comparison near (1, 1) ---")
    for r in distances:
        d = r * direction
        exact = rosenbrock(x0 + d)
        taylor = f0 + g0 @ d + 0.5 * (d @ H0 @ d)
        err = abs(exact - taylor)
        print(f"dist={r:<4} | exact={exact:.6f} | taylor={taylor:.6f} | abs_err={err:.6e}")


# ---------------------------------------------------------------------------
# 3. Matrix Gradient: grad(||Ax - b||^2) = 2 A^T (Ax - b)
# ---------------------------------------------------------------------------
def check_matrix_gradient(seed: int = 42) -> None:
    """Verify hand-derived gradient of f(x) = ||Ax - b||^2 numerically."""
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(4, 3))
    b = rng.normal(size=4)
    x = rng.normal(size=3)

    def f(v: np.ndarray) -> float:
        r = A @ v - b
        return float(r @ r)
    
    grad_analytic = 2 * A.T @ (A @ x - b)

    h = 1e-6
    grad_numeric = np.zeros_like(x)
    for i in range(x.size):
        e_i = np.zeros_like(x)
        e_i[i] = h
        grad_numeric[i] = (f(x + e_i) - f(x - e_i)) / (2.0 * h)

    print("\n--- Matrix Gradient Check ---")
    print("max abs diff:", np.max(np.abs(grad_analytic - grad_numeric)))


# ---------------------------------------------------------------------------
# 4. Gradient Descent on a 2x2 Quadratic: f(x) = 0.5 x^T Q x - b^T x
# ---------------------------------------------------------------------------
def gd_quadratic_and_plot(save_path: str = "day12/gd_quadratic.png") -> None:
    # Construct a 2x2 symmetric positive definite matrix Q
    Q = np.array([[4.0, 1.0], [1.0, 2.0]])
    b = np.array([1.0, -1.0])
    eigvals = np.linalg.eigvalsh(Q)
    L = float(np.max(eigvals))  # largest eigenvalue

    def f(x: np.ndarray) -> float:
        return float(0.5 * (x @ Q @ x) - b @ x)

    def grad_f(x: np.ndarray) -> np.ndarray:
        return Q @ x - b

    step_sizes = [0.01, 0.1, 0.5, 1.0 / L]
    x_init = np.array([-2.5, 2.5])
    iters = 50

    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    xs = np.linspace(-3.5, 3.5, 200)
    ys = np.linspace(-3.5, 3.5, 200)
    X, Y = np.meshgrid(xs, ys)
    Z = 0.5 * (Q[0, 0] * X**2 + 2 * Q[0, 1] * X * Y + Q[1, 1] * Y**2) - (b[0] * X + b[1] * Y)

    for ax, lr in zip(axes.flat, step_sizes):
        x = x_init.copy()
        path = [x.copy()]
        for _ in range(iters):
            x = x - lr * grad_f(x)
            path.append(x.copy())
            if np.linalg.norm(x) > 1e6:
                break
        path = np.array(path)

        ax.contour(X, Y, Z, levels=25, cmap="viridis")
        ax.plot(path[:, 0], path[:, 1], "r-o", markersize=2, linewidth=1.2)
        ax.set_title(f"step size = {lr:.4f} (1/L = {1.0/L:.4f})")
        ax.set_xlim(-3.5, 3.5)
        ax.set_ylim(-3.5, 3.5)

    plt.tight_layout()
    fig.savefig(save_path, dpi=150)
    print(f"\nSaved quadratic GD contour plot to {save_path}")


# ---------------------------------------------------------------------------
# 5. Gradient Descent on Rosenbrock (5000 iterations)
# ---------------------------------------------------------------------------
def gd_rosenbrock(lr: float = 1e-3, iters: int = 5000) -> None:
    x = np.array([-1.2, 1.0], dtype=float)
    for i in range(iters):
        x = x - lr * rosenbrock_grad(x)
    print("\n--- Rosenbrock GD ---")
    print(f"After {iters} iters (lr={lr}): x={x}, f(x)={rosenbrock(x):.6e}")


if __name__ == "__main__":
    # 1. Verify Hessian at a test point
    test_x = np.array([1.2, 0.8])
    H_a = rosenbrock_hessian_analytic(test_x)
    H_n = numeric_hessian(rosenbrock_grad, test_x)
    print("Hessian max abs diff:", np.max(np.abs(H_a - H_n)))

    # 2. Taylor approximation comparison
    compare_taylor_approx()

    # 3. Matrix gradient check
    check_matrix_gradient()

    # 4. Quadratic GD + contour plot
    gd_quadratic_and_plot()

    # 5. Rosenbrock GD
    gd_rosenbrock()