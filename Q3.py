# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.
# 



vilas = [1,2,3,4,5,6,7,8,9,10]

Marvellous = list(filter(lambda x:x % 2 == 1,vilas))


print("All list cut to the Odd number : ",Marvellous)
