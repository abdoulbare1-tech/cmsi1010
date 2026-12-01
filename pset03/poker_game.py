
from cards import deal, poker_classification

while True:
    user_input = input("Enter the number of players(2-10): ").strip().lower()

    if user_input == "bye" or user_input == "exit":
        break

    try:
        number_of_players = int(user_input)
    except ValueError:
        print("Please enter a valid number.")
        continue

    if number_of_players < 2 or number_of_players > 10:
        print("Number of players must be between 2 and 10.")
        continue

    hands = deal(number_of_players, 5)

    for hand in hands:
        cards = " ".join(str(card) for card in hand)
        classification = poker_classification(hand)
        print(f"{cards} is a {classification}")
