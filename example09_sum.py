import numpy as np

# input
data = input('Enter numbers separated by spaces: ')
# get python float array from input
nums = [float(x) for x in data.split() if x.strip()]

# numpy array from input
arr = np.array(nums)

# calculate sum
total = np.sum(arr)

# print result
print('Sum:', total)