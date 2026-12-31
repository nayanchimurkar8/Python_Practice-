# one dimensional array
marks = [75, 74]
total = 0
for n in marks:
    total = total + n
avg = total / len(marks)
print("avg", avg)

# more than one element present is called one dimensional array
import numpy as np
marks = np.array([78, 67, 98, 76])
avg = marks.mean()
print("Average", avg)

# zero dimensional array
marks = np.array([90])
print(marks)

# create two dimensional array
marks = np.array([
    [76, 78, 89, 76],
    [65, 66, 89, 67],
    [56, 67, 90, 97],
    [76, 78, 56, 50]
])
print(marks)

#Array Properties
print(marks.ndim)  # dimension
print(marks.shape)  # how many rows and columns are there in array
print(marks.size)  # how many numbers in array
print(marks.dtype)  # it gives which datatype in array 

import numpy as np
# Array Creation
marks = np.array([10, 20, 30, 40, 50])
print(marks)
# Create array with zeros
print(np.zeros((3, 3)))
# Create array with ones
print(np.ones((3, 3)))
# Create array from 1 to 10
print(np.arange(1, 11))
# Create array with step value
print(np.arange(1, 11, 2))
# Create 4 equally spaced values
print(np.linspace(0, 100, 4))