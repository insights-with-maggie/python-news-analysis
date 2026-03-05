import re
from collections import Counter

# Function to read the article
def read_article(filename):
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    return text


# Count specific word
def count_specific_word(text, search_word):
    words = text.lower().split()
    count = words.count(search_word.lower())
    return count


# Identify most common word
def identify_most_common_word(text):

    if text.strip() == "":
        return None

    words = re.findall(r'\b\w+\b', text.lower())

    word_counts = Counter(words)

    most_common_word = word_counts.most_common(1)[0][0]

    return most_common_word


# Calculate average word length
def calculate_average_word_length(text):

    if text.strip() == "":
        return 0

    words = re.findall(r'\b\w+\b', text)

    total_length = sum(len(word) for word in words)

    average = total_length / len(words)

    return average


# Count paragraphs
def count_paragraphs(text):

    if text.strip() == "":
        return 1

    paragraphs = text.split("\n\n")

    return len(paragraphs)


# Count sentences
def count_sentences(text):

    if text.strip() == "":
        return 1

    sentences = re.split(r'[.!?]+', text)

    sentences = [s for s in sentences if s.strip() != ""]

    return len(sentences)


# Main program
def main():

    text = read_article("article.txt")

    print("\n----- News Article Analysis -----\n")

    search_word = input("Enter a word to count: ")

    word_count = count_specific_word(text, search_word)
    print(f"\nThe word '{search_word}' appears {word_count} times.")

    most_common = identify_most_common_word(text)
    print(f"Most common word: {most_common}")

    avg_length = calculate_average_word_length(text)
    print(f"Average word length: {avg_length:.2f}")

    paragraphs = count_paragraphs(text)
    print(f"Number of paragraphs: {paragraphs}")

    sentences = count_sentences(text)
    print(f"Number of sentences: {sentences}")


if __name__ == "__main__":
    main()