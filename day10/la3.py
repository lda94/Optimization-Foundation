import numpy as np
import matplotlib.pyplot as plt


def is_psd(A: np.ndarray, tol: float = 1e-10) -> bool:
    """Return True if symmetric matrix A is positive semidefinite within tol."""
    # 1. Check that A is square and symmetric (np.allclose(A, A.T, atol=tol))
    # 2. Compute eigenvalues using np.linalg.eigvalsh(A)
    # 3. Return True if all eigenvalues are >= -tol
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        return False
    if not np.allclose(A, A.T, atol=tol):
        return False
    eigenvalues = np.linalg.eigvalsh(A)
    return bool(np.all(eigenvalues >= -tol))


def svd_low_rank_plot(save_path: str = "day10/svd_error.png") -> None:
    """Compute SVD of a random 5x4 matrix, reconstruct rank-k (k=1..4), and plot Frobenius error."""
    rng = np.random.default_rng(42)
    M = rng.standard_normal((5, 4))

    U, s, Vt = np.linalg.svd(M, full_matrices=False)
    ks = [1, 2, 3, 4]
    errors = []

    for k in ks:
        M_k = U[:, :k] @ np.diag(s[:k]) @ Vt[:k, :]
        error = np.linalg.norm(M - M_k, ord="fro")
        errors.append(error)

    plt.figure(figsize=(6, 4))
    plt.plot(ks, errors, marker="o", color="blue")
    plt.xticks(ks)
    plt.xlabel("Rank k")
    plt.ylabel("Frobenius Error")
    plt.title("SVD Low-Rank Approximation Error vs. Rank k")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

    
    


def least_squares_three_ways() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Fit a line y = m*x + b to 30 noisy 2D points using three methods."""
    rng = np.random.default_rng(42)
    x = np.linspace(0, 10, 30)
    y = 2.5 * x - 1.0 + rng.normal(0, 1.0, size=30)

    # Design matrix X with columns [x, 1]
    X = np.column_stack([x, np.ones_like(x)])

    # 1. Normal equations: theta_normal = (X^T X)^(-1) X^T y
    theta_normal = np.linalg.solve(X.T @ X, X.T @ y)

    # 2. Built-in solver: theta_lstsq, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    theta_lstsq, _, _, _ = np.linalg.lstsq(X, y, rcond=None)

    # 3. SVD pseudoinverse: compute X^+ via np.linalg.svd (U, s, Vt) and multiply by y
    U, s, Vt = np.linalg.svd(X, full_matrices=False)
    theta_svd = Vt.T @ np.diag(1.0 / s) @ U.T @ y

    return theta_normal, theta_lstsq, theta_svd


if __name__ == "__main__":
    # 1. Test is_psd on B^T B (always PSD) and an indefinite matrix
    rng = np.random.default_rng(42)
    B = rng.standard_normal((5, 3))
    assert is_psd(B.T @ B) is True

    indefinite = np.array([[2.0, 0.0], [0.0, -1.0]])
    assert is_psd(indefinite) is False

    # 2. Run SVD low-rank approximation and save plot
    svd_low_rank_plot()
    print("Saved day10/svd_error.png")

    # 3. Compare all three least-squares solvers
    t_norm, t_lstsq, t_svd = least_squares_three_ways()
    assert np.allclose(t_norm, t_lstsq, atol=1e-8)
    assert np.allclose(t_lstsq, t_svd, atol=1e-8)
    print(f"Fitted line parameters [slope, intercept]: {t_svd}")

    print("All Day 10 checks passed!")