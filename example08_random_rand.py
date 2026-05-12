import numpy as np

# input
size = int(input('Number of random values (e.g. 5): '))

# validate input
if size < 1:
	size = 1

# create random array
arr = np.random.rand(size)

# print result
print('Random array:', arr)