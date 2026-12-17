import numpy as np

array = np.array([[["A", "B", "C"], ["K", "L", "M"], ["D", "E", "F"]],
                  [["G", "H", "I"],["J", "K", "L"],["P", "Q", "R"]],
                  [["M", "N", "O"], ["R", "S", "T"], ["U", "V", "W"]]
                  ],  dtype=object)
print(array)
print(array.ndim, array.shape)

# Accessing
print(array[1, 0, 2])


word = array[1, 0, 1] + array[0, 2, 1] + array[1, 1, 2] + array[1, 1, 2] + array[2, 0, 2]
print("------------")
print(word)