import numpy as np

# print(np)
# print(np.__version__)

# List in python
my_list = [ 1, 56, "Hello", 6.0]
print(my_list)

# In numpy
arr = np.array([1, 45])
print(arr, type(arr))
arr1 = np.array([1, 45, "Hello", 6.0])
print(arr1, type(arr1))

arr = arr * 2
print(arr, type(arr))

# ndarray - nd stands for n-dimensional array

vec1 = np.array([1, 2, 3, 4, 5])
vec2 = np.array([[5], [6], [7], [8], [1]])
print(np.dot(vec1, vec2))