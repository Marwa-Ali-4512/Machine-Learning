# Creating arrays
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

print("Array:", numbers)
print("Type:", type(numbers))
print("Shape:", numbers.shape)
print("Dimensions:", numbers.ndim)
print("Data Type:", numbers.dtype)




# NumPy mathematical operations
import numpy as np

marks = np.array([70, 80, 90, 60, 85])

print("Original Marks:", marks)
print("Addition:", marks + 5)
print("Subtraction:", marks - 5)
print("Multiplication:", marks * 2)
print("Average:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Total:", np.sum(marks))



# NumPy Indexing and Slicing
import numpy as np

numbers = np.array([10, 20, 30, 40, 50, 60])

print("First Element:", numbers[0])
print("Third Element:", numbers[2])
print("Last Element:", numbers[-1])

print("First Three:", numbers[0:3])
print("Middle Elements:", numbers[2:5])
print("Every Second Element:", numbers[::2])




# NumPy 2D Arrays
import numpy as np

marks = np.array([
    [80, 90, 85],
    [75, 88, 92],
    [90, 85, 80]
])

print("Marks:\n", marks)

print("Shape:", marks.shape)
print("Dimensions:", marks.ndim)

print("First Student:", marks[0])
print("First Student's AI Marks:", marks[0][1])

print("First Column:", marks[:, 0])
print("Second Column:", marks[:, 1])

print("Average Marks:", np.mean(marks))



# Array Reshaping
import numpy as np

numbers = np.array([1, 2, 3, 4, 5, 6])

print("Original Array:", numbers)

reshaped = numbers.reshape(2, 3)

print("Reshaped Array:\n", reshaped)

print("Shape:", reshaped.shape)



# Zeros, Ones and Random Arrays
import numpy as np

zeros = np.zeros((2, 3))
ones = np.ones((3, 2))
random_numbers = np.random.randint(1, 100, size=5)

print("Zeros:\n", zeros)
print("Ones:\n", ones)
print("Random Numbers:", random_numbers)



# Filtering in NumPy
import numpy as np

marks = np.array([45, 60, 75, 30, 90, 55])

passed = marks[marks >= 50]

print("Passed Marks:", passed)



# Sorting in NumPy
import numpy as np

marks = np.array([45, 90, 60, 75, 30])

print("Ascending:", np.sort(marks))
print("Descending:", np.sort(marks)[::-1])



# NumPy Practical Exercise
import numpy as np

marks = np.array([65, 78, 90, 55, 82, 95, 70, 88])

print("Student Marks:", marks)

print("Total Students:", len(marks))
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

print("Passed Students:", marks[marks >= 50])
print("Failed Students:", marks[marks < 50])

print("Sorted Marks:", np.sort(marks))



