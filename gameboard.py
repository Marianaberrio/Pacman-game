import pygame

BLUE = (0, 0, 255)

class Wall:
    def __init__(self, x1, y1, x2, y2, filled=False):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.filled = filled

    def draw(self, screen):
        # Si es una pared rellena, dibuja un bloque completo
        if self.filled:
            x = min(self.x1, self.x2)
            y = min(self.y1, self.y2)
            width = abs(self.x2 - self.x1)
            height = abs(self.y2 - self.y1)

            pygame.draw.rect(screen, BLUE, (x, y, width, height))
            return

        thickness = 10

        # horizontal
        if self.y1 == self.y2:
            x = min(self.x1, self.x2)
            y = self.y1 - thickness // 2
            width = abs(self.x2 - self.x1)
            height = thickness

        # vertical
        elif self.x1 == self.x2:
            x = self.x1 - thickness // 2
            y = min(self.y1, self.y2)
            width = thickness
            height = abs(self.y2 - self.y1)

        else:
            return

        pygame.draw.rect(
            screen,
            BLUE,
            (x, y, width, height),
            border_radius=8
        )


class Board:
    def __init__(self):
        self.walls = []
        self.cell_size = 25

    def add_wall(self, col1, row1, col2, row2):
        x1 = col1 * self.cell_size
        y1 = row1 * self.cell_size
        x2 = col2 * self.cell_size
        y2 = row2 * self.cell_size

        wall = Wall(x1, y1, x2, y2, filled=False)
        self.walls.append(wall)

    def add_filled_wall(self, col1, row1, col2, row2):
        x1 = col1 * self.cell_size
        y1 = row1 * self.cell_size
        x2 = col2 * self.cell_size
        y2 = row2 * self.cell_size

        wall = Wall(x1, y1, x2, y2, filled=True)
        self.walls.append(wall)

    def draw(self, screen):
        for wall in self.walls:
            wall.draw(screen)