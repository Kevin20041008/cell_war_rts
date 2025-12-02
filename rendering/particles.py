import pygame
import random

class Particle:
    def __init__(self, x, y, vx, vy, life, color):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = life
        self.color = color

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.life -= dt

    def draw(self, screen):
        if self.life > 0:
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 3)

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def spawn_blink_trail(self, x, y):
        for _ in range(8):
            vx = random.uniform(-50, 50)
            vy = random.uniform(-50, 50)
            life = random.uniform(0.2, 0.5)
            self.particles.append(Particle(x, y, vx, vy, life, (150, 200, 255)))

    def spawn_hit_spark(self, x, y):
        for _ in range(10):
            vx = random.uniform(-80, 80)
            vy = random.uniform(-80, 80)
            life = random.uniform(0.1, 0.3)
            self.particles.append(Particle(x, y, vx, vy, life, (255, 220, 120)))

    def update(self, dt):
        for p in self.particles:
            p.update(dt)
        self.particles = [p for p in self.particles if p.life > 0]

    def draw(self, screen):
        for p in self.particles:
            p.draw(screen)
