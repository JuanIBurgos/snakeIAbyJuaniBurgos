import random
import pygame

class Food:
    def __init__(self, width, height, cell_size):
        self.cell_size = cell_size
        self.position = (0, 0)
        self.new_position(width, height, cell_size, [])

    def new_position(self, width, height, cell_size, snake_body):
        while True:
            x = random.randrange(0, width, cell_size)
            y = random.randrange(0, height, cell_size)
            if (x, y) not in snake_body:
                self.position = (x, y)
                break

    def draw(self, screen, color, cell_size):
        pygame.draw.rect(screen, color, (self.position[0], self.position[1], cell_size, cell_size))