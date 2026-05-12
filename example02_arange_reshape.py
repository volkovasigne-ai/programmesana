import numpy as np

# input
print('Create numbers from 0 up to n-1')
total = int(input('How many numbers do you want (e.g. 6): '))

# validate input
if total < 0:
    total = 0

# create array from 0 to n-1
arr = np.arange(total)

# print result
print('Result:', arr)