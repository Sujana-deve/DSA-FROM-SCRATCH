#check if a string is  palindrome or not using recursion
s = 'sujana'
n = len(s)

l = 0
r = n - 1

while l < r:
    if s[l] != s[r]:
        print("Not a palindrome")
        break

    l += 1
    r -= 1
else:
    print("Palindrome")
#time complexity : O(n/2) = O(n)
#space complexity : O(1)

#now using the recusion method :
def palindrome(s,l,r):
    if l >= r:
        return True
    if s[l]!=s[r]:
        return False
    return palindrome(s,l+1,r-1)
s = 'madam'
if palindrome(s,0,len(s)-1):
    print("the string is palindrome")
else:
    print("it is not palindrome")

#time complexity : O(n)
#space complexity : O(n)