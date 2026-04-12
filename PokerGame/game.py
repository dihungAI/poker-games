import random
from deck import Deck
from player import Player
from evaluator import evaluate_hand

class PokerGame:

    def __init__(self):

        self.players = [
            Player("You"),
            Player("Bot 1", is_bot=True),
            Player("Bot 2", is_bot=True),
            Player("Bot 3", is_bot=True)
        ]

        self.deck = Deck()
        self.community = []
        self.pot = 0

        self.stage = "preflop"

        # 🔥 NEW
        self.current_bet = 0

        self.winner_index = -1
        self.winner_text = ""

    # ========================
    # DEAL
    # ========================
    def deal_cards(self):

        self.deck = Deck()
        self.community = []
        self.pot = 0
        self.stage = "preflop"

        self.current_bet = 0

        self.winner_index = -1
        self.winner_text = ""

        for p in self.players:
            p.reset()

        for _ in range(2):
            for p in self.players:
                p.hand.append(self.deck.deal())

    # ========================
    # FLOP / TURN / RIVER
    # ========================
    def flop(self):
        if self.stage == "preflop":
            self.community = [self.deck.deal() for _ in range(3)]
            self.stage = "flop"

    def turn(self):
        if self.stage == "flop":
            self.community.append(self.deck.deal())
            self.stage = "turn"

    def river(self):
        if self.stage == "turn":
            self.community.append(self.deck.deal())
            self.stage = "river"

    # ========================
    # AI
    # ========================
    def evaluate_strength(self, cards):

        score, name = evaluate_hand(cards)

        mapping = {
            "High Card": 1,
            "One Pair": 2,
            "Two Pair": 3,
            "Three of a Kind": 4,
            "Straight": 5,
            "Flush": 6,
            "Full House": 7,
            "Four of a Kind": 8,
            "Straight Flush": 9,
            "Royal Flush": 10
        }

        return mapping.get(name, 1)

    def bot_decision(self, bot):

        cards = bot.hand + self.community
        strength = self.evaluate_strength(cards)

        bluff = random.random()

        if self.stage == "preflop":
            if strength >= 2 or bluff > 0.85:
                return "call"
            else:
                return "fold"

        if self.stage == "flop":
            if strength >= 5:
                return "raise"
            elif strength >= 2:
                return "call"
            else:
                return "fold"

        if self.stage in ["turn", "river"]:
            if strength >= 6:
                return "raise"
            elif strength >= 3:
                return "call"
            else:
                return "fold"

    # ========================
    # BOT ACTION
    # ========================
    def bot_turn(self):

        for p in self.players:

            if not p.is_bot or p.fold:
                continue

            action = self.bot_decision(p)

            to_call = self.current_bet

            if action == "fold":
                p.fold = True

            elif action == "call":
                self.pot += p.bet(to_call)

            elif action == "raise":
                raise_amount = to_call + 20
                self.current_bet = raise_amount
                self.pot += p.bet(raise_amount)

    # ========================
    # WINNER
    # ========================
    def determine_winner(self):

        best_score = -1
        winner = None
        winner_idx = -1
        best_name = ""

        for i, p in enumerate(self.players):

            if p.fold:
                continue

            score, name = evaluate_hand(p.hand + self.community)

            if score > best_score:
                best_score = score
                winner = p
                winner_idx = i
                best_name = name

        if winner:
            winner.chips += self.pot
            self.winner_index = winner_idx
            self.winner_text = f"{winner.name} wins ({best_name}) +{self.pot}"

        self.pot = 0