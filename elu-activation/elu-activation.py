import numpy as np

def elu(x, alpha=1.0):
    x = np.array(x)  # convert input to numpy array
    
    result = np.where(x > 0, x, alpha * (np.exp(x) - 1))
    
    return result.tolist()  # convert back to list