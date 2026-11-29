import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    val_sum=0
    if len(x)==len(y):
        for i in range(len(x)):
            for j in range(len(y)):
                if i==j:
                    val_sum+=x[i]*y[j]

    return val_sum
                