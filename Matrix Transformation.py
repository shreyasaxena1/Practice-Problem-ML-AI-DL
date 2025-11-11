## https://www.deep-ml.com/problems/7

import numpy as np

def transform_matrix(A: list[list[float | int]], 
                     T: list[list[float | int]], 
                     S: list[list[float | int]]) -> list[list[float]]:
    """
    Transforms a given matrix A using the operation T⁻¹ * A * S.
    Returns -1 if T or S are not invertible.
    """
    A = np.array(A, dtype=float)
    T = np.array(T, dtype=float)
    S = np.array(S, dtype=float)

    # Check if T and S are invertible
    if np.linalg.det(T) == 0 or np.linalg.det(S) == 0:
        return -1

    # Compute transformation: T⁻¹ * A * S
    T_inv = np.linalg.inv(T)
    transformed = T_inv @ A @ S  # matrix multiplication

    # print(A * B)  # element-wise
    # print(A @ B)  # matrix multiplication
    return transformed.tolist()
