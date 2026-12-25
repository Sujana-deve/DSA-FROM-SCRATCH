# Calculate the sum of first n natural numbers using functional recursion

def func(n):
    if n == 1:
        return 1

    return n + func(n - 1)

n = int(input("Enter n: "))
result = func(n)
print("Sum:", result)
#TIME COMPLEXITY : O(N)
#SPACE COMPLEXITY : O(N)