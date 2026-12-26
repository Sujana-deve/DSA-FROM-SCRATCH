#this program is to reverse a given array using the python's bui;t in slicing method method :
nums = [1,2,3,4,6,5,8,4]
res = nums[::-1]
print("the reverse of the given array is : ",res)

##now to do the same problem with recursion we follow the following steps : 
def reverse_array(arr, left, right):
    if left >= right:
        return

    # Swap the left and right elements
    arr[left], arr[right] = arr[right], arr[left]

    # Move towards the middle
    reverse_array(arr, left + 1, right - 1)


nums = [1, 2, 3, 4, 6, 5, 8, 4]

reverse_array(nums, 0, len(nums) - 1)

print("Reversed array:", nums)

#the time and space complexities of both methods is O(N)
#Altho the recursion makes almost N/2 swaps but big O notation ignores it so the time and space complexity with and without slicing is same
