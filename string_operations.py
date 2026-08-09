# String Operations Program

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# 1. Check substring presence
if str2 in str1:
    print("\nSubstring is present.")
else:
    print("\nSubstring is not present.")

# 2. Compare strings
if str1 == str2:
    print("Strings are equal.")
else:
    print("Strings are not equal.")

# 3. Reverse string
print("Reverse of first string:", str1[::-1])

# 4. Palindrome check
if str1 == str1[::-1]:
    print("First string is a palindrome.")
else:
    print("First string is not a palindrome.")

# 5. Frequency count of characters
print("\nCharacter Frequency:")

frequency = {}

for char in str1:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

for char, count in frequency.items():
    print(char, ":", count)