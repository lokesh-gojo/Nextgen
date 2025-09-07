import numpy as np
array = np.array([1, 2, 3, 4, 5])
print(array * 8)  # [ 8 16 24 32 40]

import numpy as np

# Normal list
list1 = [1, 2, 3, 4, 5]

# Convert to numpy array
arr = np.array(list1)

print(arr)        # [1 2 3 4 5]
print(type(arr))  # <class 'numpy.ndarray'>
print(arr.shape)  # (5,) - 1D array with 5 elements