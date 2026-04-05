import random # Imports the random module to select a random word.

# Creates a list of predefined words for the game.
words = ["python", "apple", "science", "alpha", "student"]

# Randomly selects one word from the list.
secret_word = random.choice(words)


# Creates a list of "_" equal to the length of the secret word
display_word = ["_"] * len(secret_word)

# Initializes the counter for wrong guesses
incorrect_guesses = 0

# Sets the maximum number of wrong guesses allowed
max_incorrect = 6

# Creates an empty list to store guessed letters.
guessed_letters = []

print("Welcome to Hangman!")
print("You have 6 incorrect guesses allowed.")

# Game loop
while incorrect_guesses < max_incorrect and "_" in display_word:
    print("\nWord:", " ".join(display_word))
    guess = input("Guess a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("Correct guess!")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
        print("Incorrect guesses:", incorrect_guesses)

# Final result
if "_" not in display_word:
    print("\nCongratulations! You won!")
    print("The word was:", secret_word)
else:
    print("\nGame Over!")
    print("The word was:", secret_word)
