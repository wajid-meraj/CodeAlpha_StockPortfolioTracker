import random

def hangman():
    # Predefined words
    words = ["python", "hangman", "coding", "random", "program"]
    word = random.choice(words)  # Select random word
    guessed_word = ["_"] * len(word)  # Hidden word
    attempts = 6
    guessed_letters = []

    print("Welcome to Hangman Game!")
    print("Word to guess: ", " ".join(guessed_word))

    while attempts > 0 and "_" in guessed_word:
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

        print("Word: ", " ".join(guessed_word))

    if "_" not in guessed_word:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game Over! The word was:", word)

# Run the game
hangman()