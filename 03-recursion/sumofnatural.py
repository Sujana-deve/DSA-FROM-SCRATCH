# Calculate the sum of first n natural numbers using recursion
#this is an example of parametrized recursion too

def func(sum, i, n):
    if i > n:
        print(sum)
        return

    func(sum + i, i + 1, n)


n = int(input("Enter n: "))
func(0, 1, n)
#time complexity : O(N)
#space complxity : O(N)