

import requests


def get_random_quote():
    """Fetch a random quote from QuotesHub."""
    url = "https://thequoteshub.com/api/random_quote"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        quote = data["text"]
        author = data["author"]

        return quote, author

    except Exception as error:
        print("Quote API Error:", error)
        return "Keep trying and never give up!", "Unknown"
