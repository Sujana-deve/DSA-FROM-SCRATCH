#the following program finds the factorial of a number :
def factorial(num):
    if num == 0 or num == 1:
        return 1
    return num*factorial(num-1)
num = int(input("enter a number:"))
res = factorial(num)
print(res)
#TIME COMPLEXITY : O(N)
#SPACE COMPLEXITY : O(N)