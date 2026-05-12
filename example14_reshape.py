import numpy as np

# input
data = input('Enter numbers separated by spaces: ')
# get python float array from input
nums = [float(x) for x in data.split() if x.strip()]
# numpy array from input
arr = np.array(nums)

# get new shape from input
rows = int(input('Number of rows: '))
cols = int(input('Number of columns: '))

# validate input
if rows < 1:
	rows = 1
if cols < 1:
	cols = 1

# reshape array
reshaped = np.reshape(arr, (rows, cols))

# print result
print('Reshaped:')
print(reshaped)