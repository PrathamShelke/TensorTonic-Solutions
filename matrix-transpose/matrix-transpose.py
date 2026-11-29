import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    #Step 1: Getting dimension of array
    A=np.array(A)
    r,c=A.shape

    #Step2: creating zero values array of with swapped dim
    arr_zero=np.zeros((c,r),dtype=A.dtype)

    #Step3: swapping rows and cols values
    for i in range(r):
        for j in range(c):
            arr_zero[j,i]=A[i,j]

    return arr_zero
    
    
    