import numpy as np

# input
data = input('Enter numbers separated by spaces: ')
# get python float array from input
nums = [float(x) for x in data.split() if x.strip()]

# numpy array from input
arr = np.array(nums)

# find maximum value
maximum = np.max(arr)

# print result
print('Maximum:', maximum)