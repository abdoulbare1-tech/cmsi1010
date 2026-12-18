

"""A Mad Libs game that creates random stories using user input."""

import random


templates = [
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


yes_answers = {"yes", "y", "si", "sí", "oui"}


def fill_template(story_template):
    """Replace the placeholders in a story with the user's answers."""
    text = story_template["text"]
    words = text.split()

    for word in words:
        if word.startswith(":"):
            placeholder = word[1:].rstrip(".,!?")

            if placeholder[0].lower() in "aeiou":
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

            text = text.replace(":" + placeholder, answer, 1)

    return text


while True:
    chosen_template = random.choice(templates)
    story = fill_template(chosen_template)

    print("\n" + story)
    print("\nTemplate written by " + chosen_template["author"])

    answer = input("\nDo you want to play again? ").strip().lower()

    if answer not in yes_answers:
        print("Thanks for playing!")
        break
