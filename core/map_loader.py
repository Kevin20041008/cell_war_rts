import json

class MapLoader:
    def load_map_json(self, filename):
        data = json.load(open(filename, "r", encoding="utf-8"))
        return data["tiles"], data.get("spawn_points", {})
