import pygame
import random
from config.constants import SCREEN_W, SCREEN_H, WHITE

class MainMenu:
    def __init__(self, screen):
        self.screen = screen
        self.font_big = pygame.font.SysFont("arial", 64)
        self.font = pygame.font.SysFont("arial", 32)

        self.buttons = {
            "start": pygame.Rect(SCREEN_W//2 - 150, 300, 300, 60),
            "settings": pygame.Rect(SCREEN_W//2 - 150, 380, 300, 60),
            "exit": pygame.Rect(SCREEN_W//2 - 150, 460, 300, 60),
        }

        self.bg_particles = []
        for _ in range(60):
            pos = pygame.Vector2(random.randint(0, SCREEN_W), random.randint(0, SCREEN_H))
            vel = pygame.Vector2(random.uniform(-1, 1), random.uniform(-1, 1))
            size = random.randint(2, 6)
            self.bg_particles.append([pos, vel, size])

    def update_bg(self):
        for p in self.bg_particles:
            pos, vel, size = p
            pos += vel * 0.6
            if pos.x < 0: pos.x = SCREEN_W
            if pos.x > SCREEN_W: pos.x = 0
            if pos.y < 0: pos.y = SCREEN_H
            if pos.y > SCREEN_H: pos.y = 0

    def draw_bg(self):
        for pos, vel, size in self.bg_particles:
            pygame.draw.circle(self.screen, (80, 200, 200), (int(pos.x), int(pos.y)), size)

    def draw(self):
        self.screen.fill((10, 20, 25))
        self.update_bg()
        self.draw_bg()

        title = self.font_big.render("CELL EMPIRES", True, (210, 210, 255))
        self.screen.blit(title, (SCREEN_W//2 - title.get_width()//2, 120))

        mx, my = pygame.mouse.get_pos()

        for name, rect in self.buttons.items():
            hovered = rect.collidepoint((mx, my))
            color = (90, 90, 190) if hovered else (60, 60, 140)
            pygame.draw.rect(self.screen, color, rect, border_radius=10)
            pygame.draw.rect(self.screen, WHITE, rect, 2, border_radius=10)

            text = self.font.render(name.capitalize(), True, WHITE)
            self.screen.blit(text, (rect.x + 80, rect.y + 15))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for name, rect in self.buttons.items():
                if rect.collidepoint(event.pos):
                    return name
        return None
