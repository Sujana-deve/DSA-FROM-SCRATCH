#this program is used to print all the factors of a number
#we are writing a optimal soln not considering the brute force method
from math import sqrt
number = 25
result = []
for i in range(1,int(sqrt(number))+1):
    if number%i == 0:
        result.append(i)
        if i != number//i:
            result.append(number//i)
result.sort()
print(result)
#time complexity O(sqrt(n))+o(nlogn) for sorting
#space O(k) where k is the number of factors