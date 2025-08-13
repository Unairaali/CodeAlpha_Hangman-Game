import random

# Predefined list of words
words = ["apple", "banana", "grape", "mango", "peach"]

# Select a random word
word_to_guess = random.choice(words)

# Track guessed letters and wrong guesses
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("🎯 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print(f"You have {max_wrong_guesses} incorrect guesses allowed.\n")

while True:
    display_word = ""
    for letter in word_to_guess:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    print("Word:", display_word)

    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word_to_guess)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!\n")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print("✅ Correct guess!\n")
    else:
        wrong_guesses += 1
        print(f"❌ Wrong guess! You have {max_wrong_guesses - wrong_guesses} tries left.\n")

    if wrong_guesses >= max_wrong_guesses:
        print("💀 Game Over! The word was:", word_to_guess)
        break
