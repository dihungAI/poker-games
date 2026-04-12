import random

class Deck:

    def __init__(self):
        ranks = "23456789TJQKA"
        suits = "CDHS"
        self.cards = [r+s for r in ranks for s in suits]
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()