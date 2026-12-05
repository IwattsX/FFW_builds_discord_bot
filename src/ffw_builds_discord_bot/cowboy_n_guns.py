from jokers import joker_card


class Cowboy:
    def __init__(self, jokers: list[joker_card]):
        self.jokers = jokers


class PrimaryGun:
    def __init__(self, name: str, jokers: list[joker_card]):
        self.name = name
        self.jokers = jokers


class Sidearm:
    def __init__(self, name: str, jokers: list[joker_card]):
        self.name = name
        self.jokers = jokers
