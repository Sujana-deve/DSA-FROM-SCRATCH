#the following program is used to print numbers from 1 to n using the recursion techniques
#this is an example of tail recursion
def func(i, n):

    # Base Case
    if i > n:
        return

    print(i)

    # Recursive Call : function is called after main job
    func(i + 1, n)


# Function Call
n = int(input("Enter n: "))
func(1, n)

#time complexity : O(n)
#space complexity : O(n)