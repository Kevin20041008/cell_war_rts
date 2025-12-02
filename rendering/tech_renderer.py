import pygame
from core.tech_tree import BRANCH_COLORS
from config.constants import WHITE, BLACK

NODE_W = 180
NODE_H = 70
SPACING_X = 220
SPACING_Y = 120

class TechTreeRenderer:
    def __init__(self):
        self.font = pygame.font.SysFont("arial", 16)

    def draw(self, screen, tech_sys, mouse_pos):
        hovered_node = None

        for node in tech_sys.nodes.values():
            px = 50 + node.x * SPACING_X
            py = 50 + node.y * SPACING_Y

            node.rect = pygame.Rect(px, py, NODE_W, NODE_H)

            locked = not tech_sys.can_research(node.key)
            base_color = BRANCH_COLORS[node.branch]
            color = base_color if not locked else (100, 100, 100)

            pygame.draw.rect(screen, color, node.rect, border_radius=10)

            if node.key in tech_sys.unlocked:
                pygame.draw.rect(screen, (255, 215, 0), node.rect, 3, border_radius=10)
            else:
                pygame.draw.rect(screen, (200, 200, 200), node.rect, 2, border_radius=10)

            text = self.font.render(node.name, True, BLACK)
            screen.blit(text, (px + 10, py + 10))

            if node.rect.collidepoint(mouse_pos):
                hovered_node = node

        for node in tech_sys.nodes.values():
            for pr in node.prereqs:
                pnode = tech_sys.nodes[pr]
                x1 = 50 + pnode.x * SPACING_X + NODE_W
                y1 = 50 + pnode.y * SPACING_Y + NODE_H // 2
                x2 = 50 + node.x * SPACING_X
                y2 = 50 + node.y * SPACING_Y + NODE_H // 2
                pygame.draw.line(screen, WHITE, (x1, y1), (x2, y2), 4)

        if hovered_node:
            self.draw_tooltip(screen, hovered_node, mouse_pos)

    def draw_tooltip(self, screen, node, mouse_pos):
        lines = [
            f"{node.name}",
            f"分支: {node.branch}",
            f"成本: {node.cost}",
            f"前置: {', '.join(node.prereqs) if node.prereqs else '无'}",
            f"效果: {node.effect}",
        ]

        width = 0
        for line in lines:
            width = max(width, self.font.size(line)[0])

        box = pygame.Rect(mouse_pos[0] + 15, mouse_pos[1], width + 20, 20 * len(lines))
        pygame.draw.rect(screen, (40, 40, 40), box)
        pygame.draw.rect(screen, (200, 200, 200), box, 2)

        for i, line in enumerate(lines):
            text = self.font.render(line, True, (255, 255, 255))
            screen.blit(text, (box.x + 10, box.y + 5 + i * 20))
