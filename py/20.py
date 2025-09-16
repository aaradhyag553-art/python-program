#20. Take two strings as input. Check which one is lexicographically larger (dictionary order) using if-else without using built-in functions.
# Take input
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Find the smaller length to avoid index errors
min_len = min(len(str1), len(str2))

# Compare character by character
larger = None
for i in range(min_len):
    if str1[i] != str2[i]:
        if str1[i] > str2[i]:
            larger = str1
        else:
            larger = str2
        break

# If all compared characters are same, longer string is larger
if larger is None:
    if len(str1) > len(str2):
        larger = str1
    elif len(str2) > len(str1):
        larger = str2
    else:
        larger = "Both are equal"

print("Lexicographically larger:", larger)
