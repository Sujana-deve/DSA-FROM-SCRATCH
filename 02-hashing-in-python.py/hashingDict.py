# Method 3: Optimized Approach Using Dictionary (Hashing)

n = [5, 3, 2, 2, 1, 5, 5, 7, 5,2,4,3, 10]
m = [10, 11,2, 1, 4, 5, 67, 2]

# Create an empty dictionary
hash_map = {}

# Store the frequency of each element in n
for num in n:
    hash_map[num] = hash_map.get(num, 0) + 1

# Find the frequency of each element in m
for num in m:
    print(hash_map.get(num, 0))

# Time Complexity: O(n + m) on average
# Space Complexity: O(k), where k is the number of unique elements in the list n