import math
from config.unit_stats import UNIT_STATS

class Entity:
    def __init__(self, x, y, owner, utype):
        self.x = x
        self.y = y
        self.owner = owner
        self.type = utype

        stats = UNIT_STATS[utype]
        self.hp = stats["hp"]
        self.max_hp = stats["hp"]
        self.atk = stats["atk"]
        self.range = stats["range"]
        self.speed = stats["speed"]
        self.atk_speed = stats["atk_speed"]

        self.target = None
        self.fire_cd = 0.0

        # 技能系统
        self.skills = set()
        self.evasion = 0.0
        self._split_timer = 10.0
        self.shield = False

    def update(self, dt, world):
        if self.fire_cd > 0:
            self.fire_cd -= dt

        if self.target is None or self.target.hp <= 0:
            self.target = world.closest_enemy(self)

        if self.target:
            self.move_towards(self.target.x, self.target.y, dt)

        if self.target:
            d = math.hypot(self.x - self.target.x, self.y - self.target.y)
            if d <= self.range:
                self.attack(world)

        if "auto_spawn_fast" in self.skills:
            world.skills.rapid_split(self, dt, world)

    def move_towards(self, tx, ty, dt):
        dx = tx - self.x
        dy = ty - self.y
        d = math.hypot(dx, dy)
        if d == 0:
            return
        self.x += (dx / d) * self.speed * dt
        self.y += (dy / d) * self.speed * dt

    def attack(self, world):
        if self.fire_cd > 0:
            return

        if self.target:
            if self.target.shield:
                self.target.shield = False
            else:
                self.target.hp -= self.atk

        self.fire_cd = self.atk_speed
