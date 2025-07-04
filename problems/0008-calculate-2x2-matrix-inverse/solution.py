import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]]:

	a=np.array(matrix, dtype=float)
	det_a=np.linalg.det(a)
	if det_a==0:
		return None
	a_inv=np.linalg.inv(a)
	return a_inv.tolist()