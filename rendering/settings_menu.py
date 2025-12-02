import pygame
import json
import os
from config.constants import SCREEN_W, SCREEN_H, WHITE

SETTINGS_FILE = "config/settings.json"

class SettingsMenu:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("arial", 32)
        self.small_font = pygame.font.SysFont("arial", 20)

        if os.path.exists(SETTINGS_FILE):
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                self.settings = json.load(f)
        else:
            self.settings = {
                "volume": 0.8,
                "speed": 1.0,
                "resolution": [SCREEN_W, SCREEN_H],
            }

        self.slider = pygame.Rect(400, 300, 300, 20)
        knob_x = 400 + int(self.settings["volume"] * 300)
        self.slider_knob = pygame.Rect(knob_x - 10, 290, 20, 40)
        self.dragging = False

    def draw(self):
        self.screen.fill((20, 20, 20))

        title = self.font.render("Settings", True, WHITE)
        self.screen.blit(title, (SCREEN_W//2 - title.get_width()//2, 150))

        text = self.font.render("Volume", True, WHITE)
        self.screen.blit(text, (280, 295))

        pygame.draw.rect(self.screen, (80, 80, 80), self.slider)
        pygame.draw.rect(self.screen, (200, 200, 255), self.slider_knob)

        info = self.small_font.render("ESC 返回主菜单", True, (200, 200, 200))
        self.screen.blit(info, (SCREEN_W//2 - info.get_width()//2, 600))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.slider_knob.collidepoint(event.pos):
                self.dragging = True
            elif self.slider.collidepoint(event.pos):
                self.update_volume_from_mouse(event.pos[0])

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION and self.dragging:
            self.update_volume_from_mouse(event.pos[0])

    def update_volume_from_mouse(self, mx):
        mx = max(self.slider.x, min(self.slider.x + self.slider.width, mx))
        self.slider_knob.x = mx - self.slider_knob.width // 2
        ratio = (mx - self.slider.x) / self.slider.width
        self.settings["volume"] = max(0.0, min(1.0, ratio))
        self.save()

    def save(self):
        os.makedirs("config", exist_ok=True)
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(self.settings, f, ensure_ascii=False, indent=2)
