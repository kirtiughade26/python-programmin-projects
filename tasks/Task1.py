import random

# 1. Predefined list of words
words = ["python", "django", "react", "hangman", "science"]

# 2. Randomly choose a word
word = random.choice(words)
guessed = ["_"] * len(word)   # underscores for hidden letters
attempts = 6                  # max incorrect guesses
used_letters = []             # track guessed letters

print("=== Welcome to Hangman ===")
print("Guess the word, one letter at a time!")
print("You have", attempts, "incorrect guesses allowed.")
print("Word:", " ".join(guessed))

# 3. Game loop
while attempts > 0 and "_" in guessed:
    guess = input("\nEnter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue
    if guess in used_letters:
        print("You already guessed that letter.")
        continue

    used_letters.append(guess)

    # 4. Check guess
    if guess in word:
        print("✅ Correct!")
        for i, letter in enumerate(word):
            if letter == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print("❌ Wrong! Attempts left:", attempts)

    print("Word:", " ".join(guessed))
    print("Used letters:", ", ".join(used_letters))

# 5. End of game
if "_" not in guessed:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over! The word was:", word)