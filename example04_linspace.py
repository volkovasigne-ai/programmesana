import numpy as np

# input
start = float(input('Start value (e.g. 0): '))
stop = float(input('Stop value (e.g. 1): '))
num = int(input('How many numbers (e.g. 5): '))

# validate input
if num < 1:
	num = 1

# create evenly spaced numbers
arr = np.linspace(start, stop, num)

# print result
print('Result:', arr)