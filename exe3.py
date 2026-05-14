# Exercise 3 - Palindrome checker
word = input("Enter a word to check if it is palindrome: ")

# Clean the word (remove spaces and make lowercase)
clean_word = word.replace(" ", "").lower()

# Check if it reads the same backwards
if clean_word == clean_word[::-1]:
    print(word, "is a palindrome!")
else:
    print(word, "is NOT a palindrome.")
    