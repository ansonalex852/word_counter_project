def count_words(sentence):
    # Count characters
    characters = len(sentence)

    # Count words
    words = len(sentence.split())

    # Count vowels
    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for ch in sentence if ch in vowels)

    return characters, words, vowel_count


# Get user input
user_sentence = input("Enter a sentence: ")

# Function call
characters, words, vowel_count = count_words(user_sentence)

# Structured output
print("\n--- Word Counter Results ---")
print(f"Sentence: {user_sentence}")
print(f"Number of Characters: {characters}")
print(f"Number of Words: {words}")
print(f"Number of Vowels: {vowel_count}")

