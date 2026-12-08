class Monster:
    """A single enemy: data (name, health, power, reward) + behavior (methods)."""

    def __init__(self, name, health, power, reward):
        self.name = name
        self.health = health
        self.power = power
        self.reward = reward

    def is_alive(self):
        return self.health > 0

    def take_damage(self, amount):
        self.health = self.health - amount
        if self.health < 0:
            self.health = 0
