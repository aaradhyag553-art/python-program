#12. A user enters a sentence. Print the first half and second half separately using slicing. # Take input
sentence = input("Enter a sentence: ")

# Find the middle index
mid = len(sentence) // 2

# Slice into two halves
first_half = sentence[:mid]
second_half = sentence[mid:]

print("First half:", first_half)    #print half of the sentence
print("Second half:", second_half)  #print rest half of the sentence
