#17. Input a word. If the word is a palindrome (same forward and backward), print "Palindrome", otherwise "Not Palindrome".
# Take input
word = input("Enter a word: ")

# Check palindrome using slicing
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
