import random

# Step 1: Word list
word_list = ["python", "apple", "chair", "train", "house"]

# Step 2: Select random word
selected_word = random.choice(word_list)

# Step 3: Initialize variables
guessed_letters = []
wrong_attempts = 0
max_attempts = 6

print("🎮 WELCOME TO HANGMAN GAME")
print("You have 6 chances to guess the word")

# Step 4: Game loop
while True:

    # Step 5: Display current word status
    display_word = ""
    for letter in selected_word:
        if letter in guessed_letters:
            display_word = display_word + letter + " "
        else:
            display_word = display_word + "_ "

    print("\nWord:", display_word)

    # Step 6: Check win condition
    if "_" not in display_word:
        print("\n🎉 CONGRATULATIONS! YOU WON 🎉")
        break

    # Step 7: Check loss condition
    if wrong_attempts == max_attempts:
        print("\n💀 GAME OVER!")
        print("The correct word was:", selected_word)
        break

    # Step 8: User input
    guess = input("Enter a letter: ").lower()

    # Step 9: Input validation
    if guess in guessed_letters:
        print("⚠ You already guessed that letter")
        continue

    # Step 10: Add guess to list
    guessed_letters.append(guess)

    # Step 11: Check guess
    if guess in selected_word:
        print("✅ Correct guess!")
    else:
        wrong_attempts += 1
        print("❌ Wrong guess!")
        print("Remaining attempts:", max_attempts - wrong_attempts)
