#15. Input a string. If its first and last characters are the same, print "Match", otherwise "No Match". 
# Take input
text = input("Enter a string: ")

# Check first and last character
if text[0] == text[-1]:
    print("Match")
else:
    print("No Match")
