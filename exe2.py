# Exercise 2 - Character frequency
text = "Senay sold strong cups."

# Make a dictionary to count letters
freq = {}

for char in text:
    if char.isalpha():        # only count letters, ignore spaces and .
        char = char.lower()   # make everything small letter
        if char in freq:
            freq[char] = freq[char] + 1
        else:
            freq[char] = 1

# Print the result nicely
for letter in sorted(freq):
    print(letter.upper(), "appears", freq[letter], "times")