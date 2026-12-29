# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.
# 



vilas = [10, 15, 20, 30, 45, 50, 60]

Marvellous = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, vilas))

print("This divisible by 3 and 5 :", Marvellous)

################ Output ##############################

#This divisible by 3 and 5 : [15, 30, 45, 60]