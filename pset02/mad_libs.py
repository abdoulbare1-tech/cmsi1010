

"""A Mad Libs game that creates random stories using user input."""

import random


TEMPLATES = [
    {
        "text": "A :adjective ghost is behind you!",
        "author": "Abdoul"
    },
    {
        "text": "Some :adjective :creature with a :weapon is eating :dessert.",
        "author": "Abdoul"
    },
    {
        "text": "The :adjective :noun of my family is really :adjective.",
        "author": "Abdoul"
    },
    {
        "text": "The :color :animal :action over the :adjective :plant.",
        "author": "Abdoul"
    },
    {
        "text": "A :adjective :animal ate :number :food for breakfast.",
        "author": "Abdoul"
    },
    {
        "text": "My :adjective :animal danced :adverb in the :place.",
        "author": "Abdoul"
    },
    {
        "text": "Yesterday, I saw an :animal wearing :color clothing.",
        "author": "Abdoul"
    },
    {
        "text": "The :adjective :person ran :adverb to catch the :vehicle.",
        "author": "Abdoul"
    },
    {
        "text": "My :adjective :object suddenly turned into an :animal.",
        "author": "Abdoul"
    },
    {
        "text": "The :animal likes to :verb in the :place.",
        "author": "Abdoul"
    }
]

YES_ANSWERS = {"yes", "y", "si", "sí", "oui"}


def fill_template(story_template):
    """Replace the placeholders in a story with the user's answers."""
    words = story_template["text"].split()

    for i, word in enumerate(words):
        if word.startswith(":"):
            placeholder = word[1:].rstrip(".,!?")

            if placeholder and placeholder[0].lower() in "aeiou":
                article = "an"
            else:
                article = "a"

            while True:
                answer = input(
                    f"Enter {article} {placeholder}: "
                ).strip()

                if 1 <= len(answer) <= 30:
                    break

                print("Please enter an answer between 1 and 30 characters.")

            if i > 0 and words[i - 1].lower() in ("a", "an"):
                capitalized = words[i - 1][0].isupper()

            if answer[0].lower() in "aeiou":
                words[i - 1] = "An" if capitalized else "an"
            else:
                words[i - 1] = "A" if capitalized else "a"

            punctuation = word[len(placeholder) + 1:]
            words[i] = answer + punctuation

    return " ".join(words)


def main():
    """Run the Mad Libs game."""
    while True:
        chosen_template = random.choice(TEMPLATES)
        story = fill_template(chosen_template)

        print(f"\n{story}")
        print(f"\nTemplate written by {chosen_template['author']}")

        play_again = input(
            "\nDo you want to play again? "
        ).strip().lower()

        if play_again not in YES_ANSWERS:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
