import numpy as np

def relu(x):
    x = np.array(x)  # ensure numpy array
    
    return np.maximum(0, x)  # returns numpy array