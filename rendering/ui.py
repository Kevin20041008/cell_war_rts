import pygame
from config.constants import WHITE, SCREEN_W

class UI:
    def __init__(self):
        self.font = pygame.font.SysFont("arial", 20)

    def draw(self, screen, world):
        bar_rect = pygame.Rect(0, 0, SCREEN_W, 40)
        s = pygame.Surface((bar_rect.width, bar_rect.height), pygame.SRCALPHA)
        s.fill((0, 0, 0, 160))
        screen.blit(s, (0, 0))

        player_res = int(world.resources.player_res["player"])
        ai_res = int(world.resources.player_res["ai"])
        txt_res = self.font.render(f"资源 Player: {player_res}   AI: {ai_res}", True, WHITE)
        screen.blit(txt_res, (10, 10))

        ts = world.tech["player"]
        if ts.researching:
            node = ts.nodes[ts.researching]
            perc = min(1.0, ts.progress / node.cost)
            txt_tech = self.font.render(f"研究中: {node.name} ({int(perc*100)}%)", True, WHITE)
            screen.blit(txt_tech, (350, 10))
        else:
            txt_tech = self.font.render("研究中: 无（按 T 打开科技树）", True, WHITE)
            screen.blit(txt_tech, (350, 10))

        if world.selected_unit:
            e = world.selected_unit
            info = f"{e.owner} - {e.type} HP:{int(e.hp)}/{int(e.max_hp)} ATK:{e.atk}"
            txt_unit = self.font.render(info, True, WHITE)
            screen.blit(txt_unit, (800, 10))
