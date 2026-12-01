import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    y=np.array(y)
    if y.size==0:
        return 0

    #step2
    classes,counts=np.unique(y,return_counts=True)
    if counts.size==1:
        return 0
        
    p=counts/counts.sum()
    h_s= -np.sum(p* np.log2(p))
    return h_s
    
    
    
            
            