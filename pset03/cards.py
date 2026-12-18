from dataclasses import dataclass
from random import shuffle
ACE_HIGH_STRAIGHT = [1, 10, 11, 12, 13]


@dataclass(frozen=True)
class Card:
    suit: str
    rank: int

    def __post_init__(self):
        if self.suit not in ("S", "H", "D", "C"):
            raise ValueError("suit must be one of 'S', 'H', 'D', 'C'")
        if self.rank not in range(1, 14):
            raise ValueError("rank must be an integer between 1 and 13")

    def __str__(self):
        suit_str = {"S": "♠", "H": "♥", "D": "♦", "C": "♣"}[self.suit]
        rank_str = {1: "A", 11: "J", 12: "Q", 13: "K"}.get(
            self.rank, str(self.rank))
        return f"{rank_str}{suit_str}"


def standard_deck():
    return [Card(suit, rank) for suit in "SHDC" for rank in range(1, 14)]


def shuffled_deck():
    cards = standard_deck()
    shuffle(cards)
    return cards


def deal_one_five_card_hand():
    deck = shuffled_deck()
    return set(deck[:5])


def deal(number_of_hands, cards_per_hand):
    # Booleans are not valid counts, even though bool is a subclass of int.
    if (
        not isinstance(number_of_hands, int)
        or isinstance(number_of_hands, bool)
    ):
        raise TypeError("number_of_hands must be an integer")
    if (
        not isinstance(cards_per_hand, int)
        or isinstance(cards_per_hand, bool)
    ):
        raise TypeError("cards_per_hand must be an integer")
    if number_of_hands <= 0:
        raise ValueError("number_of_hands must be positive")
    if cards_per_hand <= 0:
        raise ValueError("cards_per_hand must be positive")
    if number_of_hands * cards_per_hand > 52:
        raise ValueError("not enough cards in the deck")
    deck = shuffled_deck()
    hands = []
    for i in range(number_of_hands):
        start = i * cards_per_hand
        hand = set(deck[start:start + cards_per_hand])
        hands.append(hand)
    return hands


def poker_classification(hand):
    # An ace can be low (1) or high (above a king) in a straight.
    """Return the poker hand's classification."""
    if not isinstance(hand, set):
        raise TypeError("hand must be a set")
    if len(hand) != 5:
        raise ValueError("hand must contain exactly 5 cards")
    if not all(isinstance(card, Card) for card in hand):
        raise TypeError("hand must contain only Card objects")
    ranks = [card.rank for card in hand]
    suits = [card.suit for card in hand]

    rank_counts = [ranks.count(rank) for rank in set(ranks)]
    is_flush = len(set(suits)) == 1
    sorted_ranks = sorted(ranks)
    is_straight = (
        sorted_ranks == list(range(sorted_ranks[0], sorted_ranks[0] + 5))
        or sorted_ranks == ACE_HIGH_STRAIGHT
    )
    if is_straight and is_flush:
        if set(ranks) == {1, 10, 11, 12, 13}:
            return "Royal Flush"
        return "Straight Flush"
    if 4 in rank_counts:
        return "Four of a Kind"
    if 3 in rank_counts and 2 in rank_counts:
        return "Full House"
    if is_flush:
        return "Flush"
    if is_straight:
        return "Straight"
    if 3 in rank_counts:
        return "Three of a Kind"
    if rank_counts.count(2) == 2:
        return "Two Pair"
    if 2 in rank_counts:
        return "One Pair"
    return "High Card"
