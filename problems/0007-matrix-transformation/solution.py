import numpy as np

def transform_matrix(A: list[list[int | float]], T: list[list[int | float]], S: list[list[int | float]]) -> list[list[float]]:
    try:
        A = np.array(A, dtype=float)
        T = np.array(T, dtype=float)
        S = np.array(S, dtype=float)

        T_inv = np.linalg.inv(T)
        S_inv = np.linalg.inv(S)
        transformed_matrix = T_inv @ A @ S
        return transformed_matrix.tolist()

    except np.linalg.LinAlgError:
        return -1
