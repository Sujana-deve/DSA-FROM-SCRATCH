#we will have two lists and will try to find if a element of one list is present in another list using hashing technique
#method 1 :Bruteforce solution
n = [1,2,3,4,5,6,7,8,9]
m = [1,2,3,4,5,6,7,8,2]
for num in m:
    count = 0
    for x in n:
        if num == x:
            count += 1
    print(count)
#time complexity O(n*m) where n is the length of the first list and m is the length of the second list
#space complexity O(1) - no extra space is used
print("the next method starts")


# Method 2: Optimized Approach Using Hashing (List)

n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 11, 1, 4, 5, 67, 2]

# Create a hash list of size 11 (indices 0 to 10)
hash_list = [0] * 11

# Store the frequency of each element in n
for num in n:
    hash_list[num] += 1

# Find the frequency of each element in m
for num in m:
    if num < 0 or num > 10: #this is for constraint specific probelm whenre 1<n[i]<10
        print(0)
    else:
        print(hash_list[num])

# Time Complexity: O(n + m)
# Space Complexity: O(1) - fixed-size hash list

