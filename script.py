import numpy as np

# Create a 5D array using reshape
arr = np.array(range(16)).reshape(1, 2, 2, 2, 2)

# Print the array
print("Array:\n", arr)

# Check number of dimensions
print("Number of dimensions:", arr.ndim)

#reshape a array of 12 elements into 3,4 matrix
arr2 = np.array(range(12))
print(np.intersect1d(arr2.reshape(3, 4), arr2.reshape(2, 6)))
vs=np.where(arr2 > 3)
#find mean ,median ,standard deviation of the array
print("Mean:", np.mean(arr2))
print("Median:", np.median(arr2))
print("Standard Deviation:", np.std(arr2))

#stack two arrays vertically and horizontally
arr3 = np.array([[1, 2], [3, 4]])
arr4 = np.array([[5, 6], [7, 8]])
# Vertical stacking
arr_vertical = np.vstack((arr3, arr4))
# Horizontal stacking
arr_horizontal = np.hstack((arr3, arr4))
print("Vertical Stacking:\n", arr_vertical)
print("Horizontal Stacking:\n", arr_horizontal)
#genrate a random 3*3 matrix of random integers between 0 and 100
random_matrix = np.random.randint(0, 100, size=(3, 3))
print("Random 3x3 Matrix:\n", random_matrix)
#array from exiting array
arr5 = np.array([[1, 2], [3, 4]])
arr6 = np.array([[5, 6], [7, 8]])
# Create a new array from existing arrays
arr_new = np.array([arr5, arr6])
print("New Array from Existing Arrays:\n", arr_new)
np.frombuffer = np.frombuffer(arr_new.tobytes(), dtype=arr_new.dtype)
print("Array from Buffer:\n", np.frombuffer)
#what does buffer do
# The buffer allows you to create a new array from the raw bytes of another array, enabling efficient memory usage and data manipulation.
#create a array revese array 10 to 1
arr_reverse = np.arange(10, 0, -1)
print("Reversed Array from 10 to 1:\n", arr_reverse)
#crate a float array from 0 to 1
arr_float = np.linspace(0, 1, num=10)
print("Float Array from 0 to 1:\n", arr_float)
varst = np.linspace(1,100, num=10)
print("Float Array from 1 to 100:\n", varst)
