
import re
from collections import Counter

# Function to read file and clean words
def read_and_process(file_name):
    with open(file_name, 'r') as file:
        lines = file.readlines()

    total_lines = len(lines)
    text = ''.join(lines)

    # Remove special characters and convert to lowercase
    cleaned_text = re.sub(r'[^A-Za-z0-9\s]', '', text).lower()

    words = cleaned_text.split()

    total_words = len(words)
    total_characters = len(text)

    return lines, words, text, total_lines, total_words, total_characters


# Function to compute word frequency
def word_frequency(words):
    freq = Counter(words)

    print("\nWord Frequency (Descending):")
    for word, count in freq.most_common():
        print(f"{word}: {count}")


# Function to compute character frequency
def char_frequency(text):
    # Remove spaces for character count
    cleaned_text = text.replace(" ", "").lower()

    freq = Counter(cleaned_text)

    print("\nTop 5 Most Frequent Characters:")
    for char, count in freq.most_common(5):
        print(f"{char}: {count}")


# Main program
def main():
    file_name = input("Enter file name: ")

    lines, words, text, total_lines, total_words, total_characters = read_and_process(file_name)

    word_frequency(words)
    char_frequency(text)

    print("\n--- Statistics ---")
    print(f"Total lines: {total_lines}")
    print(f"Total words: {total_words}")
    print(f"Total characters: {total_characters}")


# Run program
main()