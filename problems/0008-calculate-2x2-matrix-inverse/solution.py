import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    # Your code here
    # 1/(a * d - b * c) times matrix with a and d swapped and b and c negative
    matrix = np.array(matrix)
    det = matrix[0][0] * matrix[1][1] - matrix[1][0] * matrix[0][1]

    if det == 0:
        return None
    else:
        matrix[0][0], matrix[1][1] = matrix[1][1], matrix[0][0]
        matrix[1][0] *= -1
        matrix[0][1] *= -1
        return (matrix / det).tolist()
        