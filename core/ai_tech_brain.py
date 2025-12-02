from math import hypot

class AITechBrain:
    """
    AI 单位战斗脑：
    - Blink 追击 / 逃跑
    - MindNet 团战 Buff
    - Shield 防爆发（目前仅玩家手动用 E，AI 这块以后可扩展）
    """
    def __init__(self):
        pass

    def update(self, dt, world):
        for e in world.entities:
            if e.owner != "ai":
                continue

            if "mind_net" in e.skills:
                enemy_count = world.count_nearby_units(e.x, e.y, owner="player", r=6)
                if enemy_count >= 3:
                    world.skills.mind_net("ai", world)

            if "blink" not in e.skills:
                continue

            target = world.closest_enemy(e)
            if not target:
                continue

            d = hypot(target.x - e.x, target.y - e.y)

            if e.hp < e.max_hp * 0.4:
                world.skills.blink(e, e.x - 3, e.y - 3, world)
                continue

            if d > e.range * 2:
                world.skills.blink(e, target.x, target.y, world)
                continue

            if target.hp < e.atk * 2:
                world.skills.blink(e, target.x, target.y, world)
                continue
