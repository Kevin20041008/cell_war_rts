import pygame
from config.constants import MAP_W, MAP_H

class MiniMap:
    def __init__(self):
        self.rect = pygame.Rect(1030, 540, 220, 160)
        self.width = self.rect.width
        self.height = self.rect.height
        self.scale_x = self.width / MAP_W
        self.scale_y = self.height / MAP_H

    def draw(self, screen, world):
        pygame.draw.rect(screen, (30, 30, 30), self.rect)
        pygame.draw.rect(screen, (120, 120, 120), self.rect, 2)

        for ent in world.entities:
            px = self.rect.x + ent.x * self.scale_x
            py = self.rect.y + ent.y * self.scale_y
            color = (0, 255, 0) if ent.owner == "player" else (255, 0, 0)
            pygame.draw.circle(screen, color, (int(px), int(py)), 3)
