#this program is used to print all the factors of a number
#we are writing a optimal soln not considering the brute force method
from math import sqrt
number = 25
result = []
for i in range(1,int(sqrt(number))+1): #this loop is used to iterate from 1 to sqrt(number) and check if the number is divisible by i or not
    if number%i == 0:
        result.append(i) #this is used to append the factor in the result list
        if i != number//i:
            result.append(number//i) 
result.sort() #you can skip just to run and check and can only inlcude if u r asked to 
print(result)
#time complexity O(sqrt(n))+o(nlogn) for sorting
#space O(k) where k is the number of factors