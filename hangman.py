import random

# Word list
words = ["python", "apple", "shiva", "human", "chair", ]

word = random.choice(words)
guessed_letters = []
wrong_guesses = 6
display_word = ["_"] * len(word)

print("Welcome to Hangman Game!")

while wrong_guesses > 0 and "_" in display_word:
    print("\nWord:", " ".join(display_word))
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
        print("Correct guess! ✅")
    else:
        wrong_guesses -= 1
        print("Wrong guess! ❌")
        print("Remaining chances:", wrong_guesses)

if "_" not in display_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)