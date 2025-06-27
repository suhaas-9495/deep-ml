import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)
    if mode =="row":
        return  list(np.mean(matrix,axis=1))
    elif mode == "column":
        return  list(np.mean(matrix,axis=0))
    else:
        raise ValueError("it should be row or column")