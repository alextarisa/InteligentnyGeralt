from oil import Oil

class Monster(Oil):
    def __init__(self, name, level, susceptibility):
        super().__init__(susceptibility)
        self.name = name
        self.level = level

