from utils import *

class Queen:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.image = pygame.image.load('images/queen.png')
        self.image = pygame.transform.smoothscale(self.image, (SQUARE_SIZE, SQUARE_SIZE))
        self.rect = self.image.get_rect(center=(self.x, self.y))