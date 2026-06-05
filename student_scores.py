import numpy as np  #importing numpy library as np

scores = np.array([72, 85, 90, 67, 88, 93, 76, 81, 95, 70]) # create scores array with students data

#Average Score

average_score = np.average(scores)
print("Average Score is: ", average_score)

#Highest Score

heighest_score = np.max(scores)
print("Heighest Score is: ", heighest_score)

#Lowest Score

lowest_score = np.min(scores)
print("Lowest Score is: ", lowest_score)

#Students above average

above_average = scores[scores > average_score]

print("Students above average: ", np.count_nonzero(above_average))

#Students below average

below_average = scores[scores < average_score]

print("Students below average: ", np.count_nonzero(below_average))