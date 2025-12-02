class ResourceSystem:
    def __init__(self):
        self.player_res = {
            "player": 100,
            "ai": 100
        }

    def gain(self, owner, amt):
        self.player_res[owner] += amt

    def spend(self, owner, amt):
        if self.player_res[owner] >= amt:
            self.player_res[owner] -= amt
            return True
        return False
