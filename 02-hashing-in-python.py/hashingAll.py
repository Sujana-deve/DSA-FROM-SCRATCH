#in the previous character hashing we only considered it for the small letters form a-z 
#following problem will provide a soln to hash all type letters , and numbers and special characters
x = 'jsjsbfj@@3#488jfjsdnbb'
y = ['a','b','@']
hashList = [0]*128
for ch in x:
    index = ord(ch)
    hashList[index]+=1
for ch in y:
    index = ord(ch)
    print(hashList[index])
#time complexity : O(n+m)
#space complexity : O(1)