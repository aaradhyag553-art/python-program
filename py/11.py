# Take input
name = input("Enter your name: ")

# Define alphabets
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower = "abcdefghijklmnopqrstuvwxyz"

# Convert to uppercase using slicing
uppercase_name = ""
for ch in name:
    if ch in lower:
        index = lower.index(ch)         # find index in lowercase
        uppercase_name += upper[index]  # pick same index from uppercase
    else:
        uppercase_name += ch

# Convert to lowercase using slicing
lowercase_name = ""
for ch in name:
    if ch in upper:
        index = upper.index(ch)         # find index in uppercase
        lowercase_name += lower[index]  # pick same index from lowercase
    else:
        lowercase_name += ch

print("Uppercase:", uppercase_name)
print("Lowercase:", lowercase_name)
