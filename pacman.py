from gameboard import Wall, Board
import pygame

pygame.init()

# Game window dimensions
WIDTH, HEIGHT = 600, 600
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pacman")

board = Board()
#bordes
board.add_wall(1,1,23,1)
board.add_wall(1,1,1,23)
board.add_wall(23,1,23,23)
board.add_wall(1,23,23,23)





running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    board.draw(screen)

    pygame.display.update()

pygame.quit()