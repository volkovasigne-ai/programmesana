import numpy as np

# input
size = int(input('Size of full array (e.g. 5): '))
value = float(input('Value to fill (e.g. 7): '))

# validate input
if size < 1:
	size = 1

# create array filled with value
arr = np.full(size, value)

# print result
print('Full array:', arr)