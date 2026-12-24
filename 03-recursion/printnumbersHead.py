#the following program is used to print numbers from 1 to n using the recursion techniques
#this is an example of head recursion

def func(i, n):

    # Base Case
    if i > n:
        return

     # Recursive Call : function is called before main job
    func(i + 1, n)
     
    print(i)



# Function Call
n = int(input("Enter n: "))
func(1, n)

#time complexity : O(n)
#space complexity : O(n)