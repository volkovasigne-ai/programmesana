import numpy as np

# input
data = input('Enter numbers separated by spaces: ')
# get python float array from input
nums = [float(x) for x in data.split() if x.strip()]

# numpy array from input
arr = np.array(nums)

# find minimum value
minimum = np.min(arr)

# print result
print('Minimum:', minimum)