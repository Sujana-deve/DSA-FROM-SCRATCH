#method 1 : to store frequency of each element in a list using dictionary
nums = [1,2,3,4,2,1,3,4,2,1,3,4,1,4,2,3,4,1,2,3,4,1,2,3,4]
freqmap = {} #this initializes the empty dictionary
for i in range(0 , len(nums)):
    if nums[i] in freqmap:
        freqmap[nums[i]] += 1 #for existing element
    else:
        freqmap[nums[i]] = 1 #for the element that exists only once in the list
print(freqmap)

#method 2:
nums = [1,2,3,4,2,1,3,4,2,1,3,4,1,4,2,3,4,1,2,3,4,1,2,3,4]
hashmap = {}
n = len(nums)
for i in range(0,n):
    hashmap[nums[i]] = hashmap.get(nums[i],0)+1 #this is used to get the value of the key if it exists otherwise it will return 0 and then we are adding 1 to it
print(hashmap)

#both of these methods are almost same and have same time and space complexity
#time complexity O(n) where n is the length of the list
#space complexity O(k) where k is the number of unique elements in the list