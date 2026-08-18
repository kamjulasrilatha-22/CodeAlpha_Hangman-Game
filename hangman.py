import random

# List of 5 predefined words
words = [
    "python",
    "computer",
    "programming",
    "developer",
    "keyboard"
]

# Select a random word
secret_word = random.choice(words)

# Store letters guessed by the player
guessed_letters = []

# Maximum incorrect guesses
max_wrong_guesses = 6
wrong_guesses = 0


print("=" * 45)
print("           HANGMAN GAME")
print("=" * 45)
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses available.\n")


# Main game loop
while wrong_guesses < max_wrong_guesses:

    # Display the word with guessed letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)

    print("Guessed letters:", guessed_letters)
    print("Wrong guesses:", wrong_guesses, "/", max_wrong_guesses)

    # Check whether the word has been completely guessed
    if all(letter in guessed_letters for letter in secret_word):
        print("\n🎉 Congratulations!")
        print("You guessed the word:", secret_word)
        break

    # Get a letter from the player
    guess = input("\nEnter a letter: ").lower().strip()

    # Check whether input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check whether the letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    # Add the letter to guessed letters
    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in secret_word:
        print("✅ Correct guess!")

    else:
        wrong_guesses += 1
        print("❌ Wrong guess!")

    print()


# If player uses all 6 wrong guesses
if wrong_guesses == max_wrong_guesses:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)