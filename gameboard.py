import pygame

BLUE  = (0, 0, 255)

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

        WALL_FILL = BLUE 
        if self.orientation == "horizontal":
            width = self.length
            height = thickness

        elif  self.orientation == "vertical":
            width = thickness
            height = self.length

        else:
            return

        pygame.draw.rect(screen, WALL_FILL, (self.x, self.y, width, height), border_radius = 8)

class Board:
    def __init__(self):
        self.walls = []
        
    def add_wall(self, wall):
