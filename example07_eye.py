import numpy as np

# input
size = int(input('Size of identity matrix (e.g. 3): '))

# validate input
if size < 1:
	size = 1

# create identity matrix
arr = np.eye(size)

# print result
print('Identity matrix:')
print(arr)