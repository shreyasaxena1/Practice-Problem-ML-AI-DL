## https://www.deep-ml.com/problems/6

import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    a = np.array(matrix)
    eigenvalues, _ = np.linalg.eig(a)
	return eigenvalues
