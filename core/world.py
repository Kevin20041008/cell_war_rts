import pygame
from core.entity import Entity
from core.map_loader import MapLoader
from core.resource import ResourceSystem
from core.skills import SkillSystem
from config.constants import *
from math import hypot

class World:
    def __init__(self):
        self.entities = []
        self.tiles = []
        self.hatcheries = []
        self.loader = MapLoader()
        self.resources = ResourceSystem()
        self.skills = SkillSystem()

        from core.tech_system import TechSystem
        self.tech = {
            "player": TechSystem(self, owner="player"),
            "ai": TechSystem(self, owner="ai"),
        }

        self.selected_unit = None

        self.global_buff = {
            "player": {"hp_mult":0.0,"atk":0.0,"speed":0.0,"vision":0,"evade":0.0,"atk_speed":0.0},
            "ai":     {"hp_mult":0.0,"atk":0.0,"speed":0.0,"vision":0,"evade":0.0,"atk_speed":0.0},
        }

        self.unlocked_units = {"player": set(), "ai": set()}
        self.unlocked_skills = {"player": set(), "ai": set()}

    def load_map_json(self, filename):
        self.tiles, spawn_info = self.loader.load_map_json(filename)

        for sp in spawn_info.get("player", []):
            self.spawn_unit("basic", "player", sp[0], sp[1])

        for sp in spawn_info.get("ai", []):
            self.spawn_unit("basic", "ai", sp[0], sp[1])

    def spawn_unit(self, unit_type, owner, x, y):
        u = Entity(x, y, owner, unit_type)

        gb = self.global_buff[owner]
        u.max_hp = int(u.max_hp * (1 + gb["hp_mult"]))
        u.hp = u.max_hp
        u.atk += gb["atk"]
        u.speed *= (1 + gb["speed"])
        u.evasion = gb["evade"]
        u.atk_speed *= max(0.05, (1 - gb["atk_speed"]))
        u.skills = set(self.unlocked_skills[owner])

        self.entities.append(u)
        return u

    def update(self, dt):
        i = 0
        while i < len(self.entities):
            self.entities[i].update(dt, self)
            i += 1

        self.entities = [e for e in self.entities if e.hp > 0]

        if self.selected_unit and self.selected_unit.hp <= 0:
            self.selected_unit = None

    def closest_enemy(self, ent):
        best = None
        best_d = 99999
        for e in self.entities:
            if e.owner != ent.owner:
                d = hypot(e.x - ent.x, e.y - ent.y)
                if d < best_d:
                    best_d = d
                    best = e
        return best

    def distance(self, a, b):
        return hypot(a.x - b.x, a.y - b.y)

    def count_nearby_units(self, x, y, owner=None, r=5):
        cnt = 0
        for e in self.entities:
            if owner and e.owner != owner:
                continue
            if hypot(e.x - x, e.y - y) <= r:
                cnt += 1
        return cnt

    def pick_unit(self, x, y, owner=None, r=0.8):
        best, best_d = None, 99999
        for e in self.entities:
            if owner and e.owner != owner:
                continue
            d = hypot(e.x - x, e.y - y)
            if d < r and d < best_d:
                best, best_d = e, d
        return best

    def handle_unit_skill_input(self, event):
        if not self.selected_unit:
            return
        if event.type != pygame.KEYDOWN:
            return

        u = self.selected_unit

        if event.key == pygame.K_q and "blink" in u.skills:
            mx, my = pygame.mouse.get_pos()
            self.skills.blink(u, mx / TILE_SIZE, my / TILE_SIZE, self)

        if event.key == pygame.K_w and "mind_net" in u.skills:
            self.skills.mind_net(u.owner, self)

        if event.key == pygame.K_e and "shield" in u.skills:
            self.skills.apply_shield(u)

    def handle_debug_spawn_input(self, event):
        if event.type != pygame.KEYDOWN:
            return

        key_to_unit = {
            pygame.K_1: "basic",
            pygame.K_2: "fast",
            pygame.K_3: "slicer",
            pygame.K_4: "war_machine",
        }
        if event.key not in key_to_unit:
            return

        utype = key_to_unit[event.key]
        owner = "player"

        basic_pool = {"basic", "fast", "tank"}
        if utype not in basic_pool and utype not in self.unlocked_units[owner]:
            return

        mx, my = pygame.mouse.get_pos()
        self.spawn_unit(utype, owner, mx / TILE_SIZE, my / TILE_SIZE)

    def apply_tech_effect(self, effect, owner="player"):
        etype, val = effect
        gb = self.global_buff[owner]

        if etype in ["hp_mult", "speed", "evade"]:
            gb[etype] += float(val)
        elif etype == "atk":
            gb["atk"] += float(val)
        elif etype == "vision":
            gb["vision"] += int(val)
        elif etype == "atk_speed":
            gb["atk_speed"] += float(val)
        elif etype == "unlock_unit":
            self.unlocked_units[owner].add(val)
        elif etype == "unlock_skill":
            self.unlocked_skills[owner].add(val)
        elif etype == "shield" and val is True:
            self.unlocked_skills[owner].add("shield")
        elif etype == "auto_spawn_fast" and val is True:
            self.unlocked_skills[owner].add("auto_spawn_fast")
        elif etype == "global_buff":
            for k in gb:
                gb[k] += val
        else:
            pass

    def estimate_strength(self, owner):
        score = 0
        for e in self.entities:
            if e.owner == owner:
                score += max(0, e.hp) + 2 * e.atk
        return score

    def tech_tree_branch_unlocked(self, owner, branch):
        ts = self.tech[owner]
        for key in ts.unlocked:
            node = ts.nodes.get(key)
            if node and node.branch == branch:
                return True
        return False
