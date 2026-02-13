# Question 3: Secret Word Game (mixed: slicing + isalpha)
# Take a word as input.
# Rules:
# If word is not alphabet only → print "Invalid word"
# Else:
# Print first 3 letters
# Print last 3 letters
# Print reversed word

word = input("word = ")

if not word.isalpha():
    print("Invalid word")
else:
    print(word[0:3])
    print(word[-3:])
    print(word[::-1])    