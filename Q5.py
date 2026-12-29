# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element. I
# 


from functools import reduce


vilas = [1,2,3,4,5,6,7,8,9,10]

Marvellous = reduce (lambda x,y:max(x,y),vilas)


print("All the maximum valus is : ",Marvellous)
