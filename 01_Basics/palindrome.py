#this program is used to check if any number is palindrome or not
#w are not converting the number into string and chweck it with python's built in slicing
n = 12321 #or to take user input n = int(input("enter number"))
num = n
result = 0
while num>0:
    ld = num%10
    result =(result*10)+ld
    num //= 10
print(n == result)