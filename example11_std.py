import numpy as np

# input
data = input('Enter numbers separated by spaces: ')
# get python float array from input
nums = [float(x) for x in data.split() if x.strip()]

# numpy array from input
arr = np.array(nums)

# calculate standard deviation
std_dev = np.std(arr)

# print result
print('Standard deviation:', std_dev)