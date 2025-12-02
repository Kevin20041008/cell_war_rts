import random

class AITechStrategy:
    """
    文明6科技树风格的 AI 科技决策系统。
    评估双方强度、资源、战斗情况，决定下一项研究科技。
    """
    def __init__(self, world):
        self.world = world
        self.ai = "ai"

    def choose_tech(self, tech_sys, world):
        if tech_sys.researching:
            return None

        enemy_strength = world.estimate_strength("player")
        my_strength = world.estimate_strength("ai")

        if enemy_strength > my_strength * 1.3:
            tech = self.pick_branch(tech_sys, branch="combat")
            if tech:
                return tech

        if world.resources.player_res["ai"] < 40:
            tech = self.pick_branch(tech_sys, branch="growth")
            if tech:
                return tech

        if world.tech_tree_branch_unlocked("player", "resistance"):
            tech = self.pick_branch(tech_sys, branch="combat")
            if tech:
                return tech

        if my_strength < enemy_strength and world.resources.player_res["ai"] > 80:
            tech = self.pick_branch(tech_sys, branch="mobility")
            if tech:
                return tech

        branches = ["growth", "combat", "mobility", "resistance", "perception"]
        random.shuffle(branches)

        for b in branches:
            tech = self.pick_branch(tech_sys, branch=b)
            if tech:
                return tech

        return None

    def pick_branch(self, tech_sys, branch):
        candidates = [
            key for key, node in tech_sys.nodes.items()
            if node.branch == branch
            and tech_sys.can_research(key)
            and key not in tech_sys.unlocked
        ]
        if candidates:
            return random.choice(candidates)
        return None
