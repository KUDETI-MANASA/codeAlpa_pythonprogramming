import random
words = ["python", "coding", "college", "student", "mobile"]
word = random.choice(words)
guessed = ""
chances = 6
print("Hangman Game")
while chances > 0:
    failed = 0
    for letter in word:
        if letter in guessed:
            print(letter, end=" ")
        else:
            print("_", end=" ")
            failed += 1
    print()
    if failed == 0:
        print("You Win!")
        break
    guess = input("Enter a letter: ").lower()
    guessed += guess
    if guess not in word:
        chances -= 1
        print("Wrong Guess! Chances Left:", chances)
    if chances == 0:
        print("You Lost! Word was:", word)
