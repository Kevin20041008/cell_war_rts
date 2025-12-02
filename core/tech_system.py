from core.tech_tree import create_tech_tree

class TechSystem:
    def __init__(self, world, owner="player"):
        self.world = world
        self.owner = owner

        self.nodes = create_tech_tree()
        self.unlocked = set()
        self.researching = None
        self.progress = 0.0
        self.research_speed = 20  # 每秒科技点

    def can_research(self, key):
        node = self.nodes.get(key)
        if not node:
            return False
        return all(p in self.unlocked for p in node.prereqs)

    def start(self, key):
        if key in self.unlocked:
            return
        if self.can_research(key):
            self.researching = key
            self.progress = 0.0

    def update(self, dt):
        if not self.researching:
            return

        node = self.nodes[self.researching]
        self.progress += dt * self.research_speed

        if self.progress >= node.cost:
            self.finish(node)

    def finish(self, node):
        self.unlocked.add(node.key)
        self.world.apply_tech_effect(node.effect, owner=self.owner)
        self.researching = None
        self.progress = 0.0
