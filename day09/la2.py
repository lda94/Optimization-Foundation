import numpy as np


def gram_schmidt(V: np.ndarray) -> np.ndarray:
    """Orthonormalize the columns of a 3x3 matrix V using Gram-Schmidt."""
    Q = V.astype(float).copy()
    n = Q.shape[1]
    
    for i in range(n):
        if i > 0:
            Q[:, i] -= Q[:, :i] @ (Q[:, :i].T @ Q[:, i])
        norm = np.linalg.norm(Q[:, i])
        if norm < 1e-12:
            raise ValueError("Columns of V are linearly dependent.")
        Q[:, i] /= norm
    
    return Q


def project_onto_subspace(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Project vector b onto the column space of A via P = A (A^T A)^-1 A^T."""
    P = A @ np.linalg.inv(A.T @ A) @ A.T
    return P @ b


def check_symmetric_eigen(A: np.ndarray, tol: float = 1e-10) -> None:
    """Compute eigenvalues/eigenvectors of symmetric A with eigh and verify Av = λv and A = V Λ V^T."""
    eigenvalues, eigenvectors = np.linalg.eigh(A)
    for i in range(len(eigenvalues)):
        v = eigenvectors[:, i]
        lam = eigenvalues[i]
        assert np.max(np.abs(A @ v - lam * v)) < tol

    A_reconstructed = eigenvectors @ np.diag(eigenvalues) @ eigenvectors.T
    assert np.max(np.abs(A - A_reconstructed)) < tol
    print("Symmetric eigendecomposition check passed!")


if __name__ == "__main__":
    tol = 1e-10

    # 1. Gram-Schmidt check on 3 linearly independent vectors in R^3
    V = np.array([
        [1.0, 1.0, 0.0],
        [1.0, 0.0, 1.0],
        [0.0, 1.0, 1.0],
    ])
    Q = gram_schmidt(V)
    assert np.max(np.abs(Q.T @ Q - np.eye(3))) < tol

    # 2a. Projection onto a 1D line
    b = np.array([2.0, 3.0, 4.0])
    A_line = np.array([[1.0], [1.0], [1.0]])
    p_line = project_onto_subspace(A_line, b)
    assert np.max(np.abs(A_line.T @ (b - p_line))) < tol

    # 2b. Projection onto a 2D subspace
    A_plane = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
        [0.0, 0.0],
    ])
    p_plane = project_onto_subspace(A_plane, b)
    assert np.max(np.abs(p_plane - np.array([2.0, 3.0, 0.0]))) < tol
    assert np.max(np.abs(A_plane.T @ (b - p_plane))) < tol

    # 3. Symmetric 3x3 eigendecomposition check
    M = np.array([
        [4.0, 1.0, 2.0],
        [1.0, 3.0, 0.0],
        [2.0, 0.0, 5.0],
    ])
    check_symmetric_eigen(M, tol=tol)

    print("All Day 9 checks passed!")