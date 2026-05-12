import numpy as np

# input
size = int(input('Size of ones array (e.g. 5): '))

# validate input
if size < 1:
	size = 1

# create ones array
arr = np.ones(size)

# print result
print('Ones array:', arr)