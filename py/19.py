#19. A user enters a sentence. Print a new string that contains only the even-indexed characters of the original sentence. 
# Take input
sentence = input("Enter a sentence: ")

# Slice with step 2 (even indices)
new_string = sentence[0::2]

print("New string with even-indexed characters:", new_string)
