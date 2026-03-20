import pygame

pygame.init()

BLACK = (0, 0, 0)
BLUE  = (0, 0, 255)

# Game window dimensions
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 23, 23

class Wall:
    def __init__(self, x, y, length, orientation):
        self.x = x
        self.y = y
        self.length = length
        self.orientation = orientation

    def draw(self, screen):
        thickness = 10
        width = 0
        height = 0

        wall_color = BLUE 
        if self.orientation == "horizontal":
            width = self.length
            height = thickness
            pygame.draw.rect(screen, wall_color, (self.x, self.y, width, height))

        elif  self.orientation == "vertical":
            width = thickness
            height = self.length
            pygame.draw.rect(screen, wall_color, (self.x, self.y, width, height))

