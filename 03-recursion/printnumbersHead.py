#the following program is used to print numbers from 1 to n using the recursion techniques

def func(i, n):

    # Base Case
    if i > n:
        return

     # Recursive Call
    func(i + 1, n)
     
    print(i)



# Function Call
n = int(input("Enter n: "))
func(1, n)

#time complexity : O(n)
#space complexity : O(n)