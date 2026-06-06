import pygame
class Player():
    def __init__(self, pos):
        self.pos = pos



    def update(self,screen):
        pygame.draw.circle(screen, "black", self.pos, 20)


class Rover():
    def __init__(self,pos):
        super().__init__(pos)

