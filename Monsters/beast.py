from monster import Monster

class Beast(Monster):
    def __init__(self, name, level):
        super().__init__(name, level, "beast", "olej_vs_bestia")
