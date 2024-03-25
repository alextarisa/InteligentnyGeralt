from oil import Oil

class Monster(Oil):
    def __init__(self, name, susceptibility):
        super().__init__(susceptibility)
        self.name = name

