##https://www.deep-ml.com/problems/10

import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
	a = np.array(vectors)
    
    # Compute covariance matrix (rowvar=False because each row is a feature)
    cov_matrix = np.cov(a, bias=False)  # or np.cov(a)
    
    return cov_matrix.tolist()
