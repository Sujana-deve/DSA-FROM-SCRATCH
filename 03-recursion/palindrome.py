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

#now dame problem using recursion
