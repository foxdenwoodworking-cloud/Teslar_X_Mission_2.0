import yaml

class PosConfig:
    def __init__(self, path: str = "pos_config.yaml"):
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        self.pos_units = data["pos_units"]

    def all_pos(self):
        return self.pos_units
