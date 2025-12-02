import pygame
from config.constants import TILE_SIZE, MAP_W, MAP_H
from config.constants import RED, GREEN, BLUE

class Renderer:
    def __init__(self):
        self.owner_colors = {
            "player": GREEN,
            "ai": RED,
        }

    def draw_map(self, screen, world):
        for y in range(MAP_H):
            for x in range(MAP_W):
                rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                pygame.draw.rect(screen, (30, 30, 30), rect)
                pygame.draw.rect(screen, (50, 50, 50), rect, 1)

    def draw_units(self, screen, world):
        for e in world.entities:
            color = self.owner_colors.get(e.owner, BLUE)
            px = int(e.x * TILE_SIZE)
            py = int(e.y * TILE_SIZE)

            rect = pygame.Rect(px, py, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, color, rect)

            hp_ratio = max(0.0, e.hp) / max(1.0, e.max_hp)
            bar_w = int(TILE_SIZE * hp_ratio)
            bar_rect_back = pygame.Rect(px, py - 5, TILE_SIZE, 4)
            bar_rect = pygame.Rect(px, py - 5, bar_w, 4)
            pygame.draw.rect(screen, (100, 0, 0), bar_rect_back)
            pygame.draw.rect(screen, (0, 200, 0), bar_rect)

            # 选中描边
            if world.selected_unit == e:
                pygame.draw.rect(screen, (255, 255, 255), rect, 2)
