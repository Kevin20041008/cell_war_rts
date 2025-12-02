import pygame
from core.world import World
from rendering.renderer import Renderer
from rendering.tech_renderer import TechTreeRenderer
from rendering.main_menu import MainMenu
from rendering.settings_menu import SettingsMenu
from rendering.ui import UI
from rendering.minimap import MiniMap
from core.campaign import Campaign
from core.ai_tech import AITechStrategy
from config.constants import *

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
clock = pygame.time.Clock()

def main():
    menu = MainMenu(screen)
    settings_menu = SettingsMenu(screen)
    campaign = Campaign()

    world = None
    minimap = MiniMap()
    tech_renderer = TechTreeRenderer()
    ui = UI()

    game_state = "menu"   # menu / settings / game
    tech_tree_open = False
    ai_tech = None
    renderer = None

    while True:
        # ✅ dt 用“秒”
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            # ===== 主菜单 =====
            if game_state == "menu":
                res = menu.handle_event(event)
                if res == "start":
                    world = World()
                    campaign.load_level(0, world)
                    ai_tech = AITechStrategy(world)
                    renderer = Renderer()
                    tech_tree_open = False
                    game_state = "game"
                elif res == "settings":
                    game_state = "settings"
                elif res == "exit":
                    return

            # ===== 设置 =====
            elif game_state == "settings":
                settings_menu.handle_event(event)
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    game_state = "menu"

            # ===== 游戏 =====
            elif game_state == "game":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_t:
                        tech_tree_open = not tech_tree_open

                    # ✅ 调试召唤：1/2/3/4
                    if not tech_tree_open:
                        world.handle_debug_spawn_input(event)

                # ✅ 鼠标左键选中单位
                if not tech_tree_open and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mx, my = event.pos
                    world.selected_unit = world.pick_unit(mx / TILE_SIZE, my / TILE_SIZE, owner="player")

                # 科技树点击研究
                if tech_tree_open and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for key, node in world.tech["player"].nodes.items():
                        if node.rect and node.rect.collidepoint(event.pos):
                            world.tech["player"].start(key)

                # 技能按键
                if not tech_tree_open:
                    world.handle_unit_skill_input(event)

        # ===== 渲染阶段 =====
        if game_state == "menu":
            menu.draw()
            pygame.display.flip()
            continue

        if game_state == "settings":
            settings_menu.draw()
            pygame.display.flip()
            continue

        screen.fill((20, 20, 20))

        if tech_tree_open:
            tech_renderer.draw(screen, world.tech["player"], pygame.mouse.get_pos())
        else:
            world.update(dt)
            world.tech["player"].update(dt)
            world.tech["ai"].update(dt)

            ai_choice = ai_tech.choose_tech(world.tech["ai"], world)
            if ai_choice:
                world.tech["ai"].start(ai_choice)

            renderer.draw_map(screen, world)
            renderer.draw_units(screen, world)
            minimap.draw(screen, world)
            ui.draw(screen, world)

        pygame.display.flip()


if __name__ == "__main__":
    main()
