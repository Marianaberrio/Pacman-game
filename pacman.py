from gameboard import Wall, Board
import pygame

pygame.init()

# Game window dimensions
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 23, 23
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pacman")
wall1 = Wall(100, 100, 200, "horizontal")
wall2 = Wall(300, 150, 120, "vertical")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    wall1.draw(screen)
    wall2.draw(screen)

    pygame.display.update()

pygame.quit()