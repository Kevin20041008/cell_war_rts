class TechNode:
    def __init__(self, key, name, desc, branch, cost, prereqs, effect):
        self.key = key
        self.name = name
        self.desc = desc
        self.branch = branch
        self.cost = cost
        self.prereqs = prereqs
        self.effect = effect

        self.x = 0
        self.y = 0
        self.rect = None
