import pygame

class DealAnimation:
    def __init__(self, start, end, img):
        self.x, self.y = start
        self.tx, self.ty = end
        self.img = img
        self.done = False

    def update(self):
        dx = self.tx - self.x
        dy = self.ty - self.y

        if abs(dx) < 5 and abs(dy) < 5:
            self.done = True
            self.x, self.y = self.tx, self.ty
            return

        self.x += dx * 0.2
        self.y += dy * 0.2

    def draw(self, screen):
        screen.blit(self.img, (self.x, self.y))