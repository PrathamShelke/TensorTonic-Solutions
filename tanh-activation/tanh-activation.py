import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x_new=np.asarray(x)
    return (np.exp(x_new)- np.exp(-x_new))/ (np.exp(x_new)+np.exp(-x_new))