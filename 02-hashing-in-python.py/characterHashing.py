#this program is used to hash characters 
#following are our inputs
#the constraints for this are a<s[i]<z , meaning this is for small letters 
x = 'ahjbsdjhbsjnskaaaaaaaaaajcjhbdshfgerhycbnbnbncxcbbnxb'
y = ['a','e','b','l']
hashList = [0]*26
for ch in x:
    asciiValue= ord(ch)
    index = asciiValue - 97
    hashList[index] += 1
for ch in y:
    asciiValue = ord(ch)
    index = asciiValue - 97
    print(hashList[index])

#time complexity : O(n+m)
#space complexity : O(1)