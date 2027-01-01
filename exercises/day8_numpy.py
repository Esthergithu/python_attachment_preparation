#Import numpy and an array
import numpy as np

numbers = np.array([10, 20, 30, 40, 50])
print(numbers)

numbers_multiplied = numbers * 2
print(numbers_multiplied)

#Creating arrays
#An array with 0s
zeros = np.zeros(5)
print(zeros)

#An array with ones
ones = np.ones(6)
print(ones)

arange = np.arange(1, 11)
print(arange)

#Understanding array dimensions
#2D Dimensions
data = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(data.ndim)
print(data.shape)
print(data.size)

#Exercise1
numbers = np.array([5, 10, 15, 20, 25])
numbers[0] = 50
numbers[3] = 200

print(numbers)

#Exercise 2
prices = np.array([100, 200, 300, 400, 500])

print(prices + 50)
print(prices - 20)
print(prices * 1.10)
print(prices * 0.90)

#Exercise 3 Numpy's statistical functions
scores = np.array([55, 60, 70, 75, 80, 85, 90, 95])

print(np.sum(scores))
print(np.mean(scores))
print(np.max(scores))
print(np.min(scores))
print(np.std(scores))

#Exercise 4 Student performance dataset
student_scores = np.array([
    [65, 70, 80],
    [75, 85, 90],
    [55, 60, 70],
    [80, 90, 95]
])

#Print the entire dataset
print(student_scores)
print(student_scores[0, 1])
print(student_scores[2])
print(np.mean(student_scores))

#Average score for each student
print("Average per student:", np.mean(student_scores, axis=1))
#Average for each subject
print("Average per subject:", np.mean(student_scores, axis = 0))

#Highest score in the entire dataset
print("Highest score:", np.max(student_scores))

#Lowest score in the entire dataset
print("Lowest score:", np.min(student_scores))

#Last exercise
array = np.array([20, 40, 60, 80, 100])
print(array)

#Average score
print("Average score:", np.mean(array))

#Highest value
print("Highest value:", np.max(array))