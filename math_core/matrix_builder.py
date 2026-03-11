import numpy as np

def get_matrix(E, N):

    A = N @ np.linalg.inv(E)

    return A