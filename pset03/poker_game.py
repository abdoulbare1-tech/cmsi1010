"""Run a five-card poker game for 2 to 10 players."""

from cards import deal, poker_classification


MIN_PLAYERS = 2
MAX_PLAYERS = 10
CARDS_PER_HAND = 5


def main():
    """Run the poker game until the player chooses to exit."""
    while True:
        user_input = input(
            f"Enter the number of players ({MIN_PLAYERS}-{MAX_PLAYERS}): "
        ).strip().lower()

        if user_input in ("bye", "exit"):
            print("Thanks for playing!")
            break

        try:
            number_of_players = int(user_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not MIN_PLAYERS <= number_of_players <= MAX_PLAYERS:
            print(
                f"Number of players must be between "
                f"{MIN_PLAYERS} and {MAX_PLAYERS}."
            )
            continue

        hands = deal(number_of_players, CARDS_PER_HAND)

        for hand in hands:
            hand_text = " ".join(str(card) for card in hand)
            classification = poker_classification(hand)
            print(f"{hand_text} is a {classification}")


if __name__ == "__main__":
    main()
