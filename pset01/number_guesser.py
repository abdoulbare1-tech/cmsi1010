"""A number guessing game where the player guesses a number from 1 to 1000."""

import random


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
            break

        if not user_input.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print("Congratulations! You guessed the number!")
            print(f"You guessed it in {attempts} attempts.")
            break

    if command in ("bye", "exit"):
        break
