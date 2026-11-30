import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    np_arr=np.array(v)
    len_arr=len(np_arr)

    #creating n*n zero matrix of same dim of np_arr
    diag_matrix=np.zeros((len_arr,len_arr),dtype=np_arr.dtype)

    for i in range(len_arr):
        diag_matrix[i,i]=np_arr[i]

    return diag_matrix