n = 1253
num = n
total = 0 
nod = len(str(n))
while num>0:
    ld = num%10 #extracted last digit
    total = total + (ld**nod) #it is used to calculate the sum of the digits raised to the power of number of digits
    num //=10 #this is used to remove the last digit from the number
print(total == n) #it will print true or false based on condition
#time complexity O(logn)
#space complexity O(1)