#this program is used to check if any number is palindrome or not
#w are not converting the number into string and chweck it with python's built in slicing
n = 12321 #or to take user input n = int(input("enter number"))
num = n
result = 0
while num>0:
    ld = num%10 #extracted last digit
    result =(result*10)+ld #it is used to reverse the number
    num //= 10 #this is used to remove the last digit from the number
print(n == result) #it will print true or false based on condition 

#time complexity O(logn)
#space complexity O(1)