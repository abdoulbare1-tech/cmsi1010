
"""A number guessing game where the player guesses a number from 1 to 1000."""

import random


def main():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 1000.")
    print("Invalid inputs do not count as attempts.")

    while True:
        secret_number = random.randint(1, 1000)
        attempts = 0

        while True:
            user_input = input(
                "Enter your guess (or type 'bye' or 'exit' to quit): "
            )

            command = user_input.strip().lower()

            if command in ("bye", "exit"):
                print("Thanks for playing!")
                return

            if not command.isdigit():
                print("Please enter a valid number.")
                continue

            guess = int(command)
            attempts += 1

            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print("Congratulations! You guessed the number!")
                print(f"You guessed it in {attempts} attempts.")
                print("Let's play again!")
                break


if __name__ == "__main__":
    main()
