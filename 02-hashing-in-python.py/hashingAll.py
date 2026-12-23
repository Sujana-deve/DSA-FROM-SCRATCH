#in the previous character hashing we only considered it for the small letters form a-z 
#following problem will provide a soln to hash all type letters , and numbers and special characters
x = 'jsjsbfj@@3#488jfjsdnbb'
y = ['a','b','@']
hashList = [0]*128
for ch in x:  #this block traverses x and stores the precomputed frequeny of character is x
    index = ord(ch)
    hashList[index]+=1
for ch in y: #this checks for y and checks if characters in y are present in x or not and if yes how many times 
    index = ord(ch)
    print(hashList[index])
#time complexity : O(n+m)
#space complexity : O(1)