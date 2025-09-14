# ********************************************************
# Name: Kogee Dozier
# Class: CIS261
# Lab: Deck of Cards Program
# ********************************************************

import random

class Card:
    # constructor (__init__) to initialize rank and suit
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    # string representation
    def __str__(self):
        return f"{self.rank} of {self.suit}"

    # optional: makes lists of cards print nicely
    def __repr__(self):
        return str(self)


class Deck:
    # constructor (__init__) to initialize deck as list of Card objects
    def __init__(self):
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
                 "J", "Q", "K", "A"]
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        self.deck = [Card(rank, suit) for suit in suits for rank in ranks]

    # shuffle the deck
    def shuffle(self):
        random.shuffle(self.deck)

    # deal cards
    def deal(self, num_cards):
        if num_cards > len(self.deck):
            raise ValueError("Not enough cards left to deal.")
        dealt_cards = self.deck[:num_cards]
        self.deck = self.deck[num_cards:]
        return dealt_cards

    # count remaining cards
    def count_cards(self):
        return len(self.deck)


# Test your Card and Deck classes here
def main():
    deck = Deck()
    print(f"Created a new deck with {deck.count_cards()} cards.")

    deck.shuffle()
    print("Shuffled the deck!")

    dealt = deck.deal(5)
    print("Dealt 5 cards:")
    for card in dealt:
        print(card)

    print(f"Cards left in deck: {deck.count_cards()}")


if __name__ == "__main__":
    main()