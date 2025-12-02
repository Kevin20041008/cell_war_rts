from dataclasses import dataclass

@dataclass
class CampaignLevel:
    name: str
    mapfile: str
    objective: str
    ai_start_tech: list

class Campaign:
    def __init__(self):
        self.levels = [
            CampaignLevel(
                name="教程：细胞觉醒",
                mapfile="assets/maps/level1.json",
                objective="击败敌方所有单位",
                ai_start_tech=["growth_1"]
            ),
            CampaignLevel(
                name="边界争夺",
                mapfile="assets/maps/level2.json",
                objective="占领资源富集区",
                ai_start_tech=["combat_1", "mob_1"]
            ),
            CampaignLevel(
                name="蜂群之战",
                mapfile="assets/maps/level3.json",
                objective="摧毁敌方巢穴",
                ai_start_tech=["combat_1", "combat_2", "mob_1", "perc_1"]
            ),
        ]
        self.current_index = 0
        self.current_level = None

    def load_level(self, idx, world):
        if idx < 0 or idx >= len(self.levels):
            idx = 0
        self.current_index = idx
        lvl = self.levels[idx]
        self.current_level = lvl

        world.load_map_json(lvl.mapfile)

        ai_tech_sys = world.tech["ai"]
        for tk in lvl.ai_start_tech:
            if tk in ai_tech_sys.nodes:
                ai_tech_sys.unlocked.add(tk)
                world.apply_tech_effect(ai_tech_sys.nodes[tk].effect, owner="ai")

    def next_level(self, world):
        nxt = (self.current_index + 1) % len(self.levels)
        self.load_level(nxt, world)
