import random

class Player:

    def __init__(self,name,is_bot=False):
        self.name = name
        self.is_bot = is_bot
        self.hand = []
        self.chips = 1000
        self.fold = False

    def reset(self):
        self.hand = []
        self.fold = False

    def bet(self,amount):
        if self.chips >= amount:
            self.chips -= amount
            return amount
        return 0

    def ai_action(self):
        return random.choice(["call","raise","fold"])