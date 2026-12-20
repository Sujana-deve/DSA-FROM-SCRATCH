
# The following Program is  to extract digits from a given number
# Example: 1234 will be extracted as 4,3,2,1

number = 1234 #or to take user input number = int(input("enter number"))
n = number

# Continue extracting digits until n becomes 0
while n > 0:
    digit = n % 10      # Extracts the last digit
    print(digit)        # Prints the extracted digit
    n = n // 10         # Removes the last digit

#Time complexity O(logn)
#Space Complexity O(1)
