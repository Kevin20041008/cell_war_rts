import json
import os

DEFAULT_SAVE = "save.json"

class SaveLoad:
    def __init__(self, filename=DEFAULT_SAVE):
        self.filename = filename

    def save(self, world):
        data = {
            "entities": [
                {"x": e.x, "y": e.y, "owner": e.owner, "type": e.type, "hp": e.hp}
                for e in world.entities
            ],
            "player_tech": list(world.tech["player"].unlocked),
            "ai_tech": list(world.tech["ai"].unlocked),
            "resources": world.resources.player_res,
        }

        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self, world):
        if not os.path.exists(self.filename):
            print("[SaveLoad] 存档文件不存在，跳过读取。")
            return

        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        world.entities.clear()
        world.selected_unit = None

        # ✅ 重置科技相关状态，避免重复叠 buff
        world.unlocked_units = {"player": set(), "ai": set()}
        world.unlocked_skills = {"player": set(), "ai": set()}
        world.global_buff = {
            "player": {"hp_mult":0.0,"atk":0.0,"speed":0.0,"vision":0,"evade":0.0,"atk_speed":0.0},
            "ai":     {"hp_mult":0.0,"atk":0.0,"speed":0.0,"vision":0,"evade":0.0,"atk_speed":0.0},
        }

        world.tech["player"].unlocked = set(data.get("player_tech", []))
        world.tech["ai"].unlocked = set(data.get("ai_tech", []))
        world.tech["player"].researching = None
        world.tech["ai"].researching = None
        world.tech["player"].progress = 0.0
        world.tech["ai"].progress = 0.0

        for owner_key in ["player", "ai"]:
            ts = world.tech[owner_key]
            for tk in ts.unlocked:
                node = ts.nodes.get(tk)
                if node:
                    world.apply_tech_effect(node.effect, owner=owner_key)

        for ent in data.get("entities", []):
            u = world.spawn_unit(ent["type"], ent["owner"], ent["x"], ent["y"])
            u.hp = ent.get("hp", u.hp)

        world.resources.player_res = data.get("resources", world.resources.player_res)
