import numpy as np


def check_matmul() -> None:
    # 1. Multiply a 2x3 matrix by a 3x2 matrix by hand, then check with @
    A = np.array([[1, 2, 3], [4, 5, 6]], dtype=float)
    B = np.array([[7, 8], [9, 10], [11, 12]], dtype=float)
    hand_AB = np.array([[58.0, 64.0], [139.0, 154.0]])
    numpy_AB = A @ B

    assert np.allclose(numpy_AB, hand_AB), f"Mismatch: {numpy_AB} != {hand_AB}"
    print("check_matmul passed")


def check_ranks() -> None:
    # 2. Compute np.linalg.matrix_rank for 3 matrices: full-rank, rank-deficient, and wide
    M_full = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 10]], dtype=float)  # Full rank
    M_deficient = np.array([[1, 2, 3], [2, 4, 6], [3, 6, 9]], dtype=float)  # Rank-deficient
    M_wide = np.array([[1, 2, 3, 4], [5, 6, 7, 8]], dtype=float)  # Wide matrix

    assert np.linalg.matrix_rank(M_full) == 3, f"Full rank matrix rank check failed"
    assert np.linalg.matrix_rank(M_deficient) == 1, f"Rank-deficient matrix rank check failed"
    assert np.linalg.matrix_rank(M_wide) == 2, f"Wide matrix rank check failed"

    print("check_ranks passed")


def check_linear_independence() -> None:
    # 3. Test linear independence of 3 vectors in R^3
    v1 = np.array([1, 0, 0], dtype=float)
    v2 = np.array([0, 1, 0], dtype=float)
    v3 = np.array([0, 0, 1], dtype=float)
    matrix = np.column_stack((v1, v2, v3))
    assert np.linalg.matrix_rank(matrix) == 3, "Linear independence check failed for standard basis vectors"

    v4 = np.array([1, 1, 1], dtype=float)
    matrix2 = np.column_stack((v1, v2, v4))
    assert np.linalg.matrix_rank(matrix2) == 3, "Linear independence check failed for v1, v2, v4"
    print("check_linear_independence passed")
    


def check_norms_and_distances() -> None:
    x = np.array([1, 2, 3], dtype=float)
    p = np.array([4, 5, 6], dtype=float)
    q = np.array([7, 8, 9], dtype=float)

    L1 = np.linalg.norm(x, ord=1)
    L2 = np.linalg.norm(x, ord=2)
    L_inf = np.linalg.norm(x, ord=np.inf)

    dist_L1 = np.linalg.norm(p - q, ord=1)
    dist_L2 = np.linalg.norm(p - q, ord=2)
    dist_Linf = np.linalg.norm(p - q, ord=np.inf)

    assert np.isclose(L1, 6.0), f"L1 norm check failed: {L1} != 6.0"
    assert np.isclose(L2, np.sqrt(14)), f"L2 norm check failed: {L2} != sqrt(14)"
    assert np.isclose(L_inf, 3.0), f"L_inf norm check failed: {L_inf} != 3.0"

    assert np.isclose(dist_L1, 9.0), f"L1 distance check failed: {dist_L1} != 9.0"
    assert np.isclose(dist_L2, np.sqrt(27)), f"L2 distance check failed: {dist_L2} != sqrt(27)"
    assert np.isclose(dist_Linf, 3.0), f"L_inf distance check failed: {dist_Linf} != 3.0"

    print("check_norms_and_distances passed")



def check_transpose_identity() -> None:
    # 5. Verify (AB)^T = B^T A^T on random matrices
    A = np.random.rand(3, 4)
    B = np.random.rand(4, 2)
    left_side = (A @ B).T
    right_side = B.T @ A.T

    assert np.allclose(left_side, right_side), f"Transpose identity check failed: {left_side} != {right_side}"
    print("check_transpose_identity passed")


if __name__ == "__main__":
    check_matmul()
    check_ranks()
    check_linear_independence()
    check_norms_and_distances()
    check_transpose_identity()
    print("All Day 8 checks passed!")