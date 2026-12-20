#this program us used to count the number of digits in a number
number = 1234 #or to take user input number = int(input("enter number"))
n = number
count = 0
while n >0:
    count +=1
    n = n//10

print(count)
#time complexity O(logn)
#Space Complexity O(1)