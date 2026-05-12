import numpy as np

# input
rows = int(input('Number of rows (e.g. 2): '))
cols = int(input('Number of columns (e.g. 3): '))

# validate input
if rows < 1:
	rows = 1
if cols < 1:
	cols = 1

# create zeros matrix
arr = np.zeros((rows, cols))

# print result
print('Zeros table:')
print(arr)