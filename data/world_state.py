class WorldState:
    def __init__(self, year):
        self.year = year
        self.nations = {}
        self.global_tension = 0.5