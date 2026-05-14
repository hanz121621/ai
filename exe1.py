# Exercise 1 - Count vowels
text = "Senay sold strong cups."
vowels = "aeiouAEIOU"   # all vowels, big and small letters
count = 0

for letter in text:
    if letter in vowels:
        count = count + 1

print("Number of vowels:", count)