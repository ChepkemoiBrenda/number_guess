import random
def play_game():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100...")

    # Step 1: computer chooses a number
    secret_number = random.randint(1, 100)

    while True:
        # Step 2: ask user for a guess
        guess = int(input("Enter your guess: "))

        # Step 3: check guess
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! The number was {secret_number}. You win!")
            break

if __name__ == "__main__":
    play_game()
