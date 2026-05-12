import numpy as np

# input
data = input('Enter numbers separated by spaces: ')
# get python float array from input
nums = [float(x) for x in data.split() if x.strip()]

# numpy array from input
arr = np.array(nums)

# calculate mean
average = np.mean(arr)

# print result
print('Mean:', average)