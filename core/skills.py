import math
import random

class SkillSystem:
    def __init__(self):
        pass

    def blink(self, entity, tx, ty, world):
        max_range = 4
        dx = tx - entity.x
        dy = ty - entity.y
        dist = math.hypot(dx, dy)

        if dist > max_range:
            scale = max_range / dist
            tx = entity.x + dx * scale
            ty = entity.y + dy * scale

        entity.x = tx
        entity.y = ty

    def mind_net(self, owner, world):
        buff = 1.10
        for e in world.entities:
            if e.owner == owner:
                e.atk *= buff
                e.speed *= buff
                e.hp *= buff

    def rapid_split(self, entity, dt, world):
        entity._split_timer -= dt
        if entity._split_timer <= 0:
            entity._split_timer = 10.0
            nx = entity.x + random.uniform(-1, 1)
            ny = entity.y + random.uniform(-1, 1)
            world.spawn_unit("fast", entity.owner, nx, ny)

    def apply_shield(self, entity):
        entity.shield = True

    def consume_shield(self, entity):
        if getattr(entity, "shield", False):
            entity.shield = False
            return True
        return False
