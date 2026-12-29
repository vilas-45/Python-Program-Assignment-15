# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce



vilas = [1, 2, 3, 4, 5]

Marvellous = reduce(lambda x, y: x * y, vilas)

print("all element peoduct :", Marvellous)

#################### Output ####################

#   all element peoduct : 120