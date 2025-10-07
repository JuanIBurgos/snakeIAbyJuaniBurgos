import pygame

class Snake:
    def __init__(self):
        self.body = [(100, 100), (80, 100), (60, 100)]
        self.direction = "RIGHT"
        self.grow_pending = False

    def change_direction(self, new_direction):
        opposites = {"UP":"DOWN", "DOWN":"UP", "LEFT":"RIGHT", "RIGHT":"LEFT"}
        if new_direction != opposites.get(self.direction):
            self.direction = new_direction

    def move(self):
        x, y = self.body[0]
        if self.direction == "UP":
            y -= 20
        elif self.direction == "DOWN":
            y += 20
        elif self.direction == "LEFT":
            x -= 20
        elif self.direction == "RIGHT":
            x += 20

        new_head = (x, y)
        self.body.insert(0, new_head)

        if self.grow_pending:
            self.grow_pending = False
        else:
            self.body.pop()

    def grow(self):
        self.grow_pending = True

    def reset(self):
        """Reinicia la serpiente a su estado inicial"""
        self.body = [(100, 100), (80, 100), (60, 100)]
        self.direction = "RIGHT"
        self.grow_pending = False

    def draw(self, screen, color, cell_size):
        for (x, y) in self.body:
            pygame.draw.rect(screen, color, (x, y, cell_size, cell_size))