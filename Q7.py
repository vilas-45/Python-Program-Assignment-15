# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.
# 



vilas = ["vilas","rushikesh","om","jay","shubham"]

Marvellous = list(filter(lambda x:len(x) > 5,vilas))


print("strings having length greater than 5 is : ",Marvellous)

######################### OUTPUT #####################################

# strings having length greater than 5 is :  ['rushikesh', 'shubham']