# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health

    def attack(self, opponent):
        opponent.health -= self.attack_power
        print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    # heal
    def heal(self):
        heal_amount = 20
        self.health = min(self.health + heal_amount, self.max_health)
        print(
            f"{self.name} heals for {heal_amount}! Current health: {self.health}/{self.max_health}"
        )

    def display_stats(self):
        print(
            f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}"
        )


# Kiro class (inherits from Character)
class Kiro(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def special_ability_1(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage
        print(f"{self.name} uses power slash for {damage} damage!")

    def special_ability_2(self, opponent):
        print(f"{self.name} brace for impact and reduce next attack damage by half!")


# Zane class (inherits from Character)
class Zane(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)

    def special_ability_1(self, opponent):
        damage = self.attack_power + 15
        opponent.health -= damage
        print(f"{self.name} casts fireball for {damage} damage!")

    def special_ability_2(self, opponent):
        print(f"{self.name} teleports to dodge the next attack!")


# Archer to Lyna


class Lyna(Character):  # Fast Ranged Attacker
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=20)

    def special_ability_1(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} performs quick shot for {damage} damage!")

    def special_ability_2(self, opponent):
        print(f"{self.name} evades, avoiding the next attack!")


# Paladin to Orin


class Orin(Character):  # Defensive healer
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=22)

    def special_ability_1(self, opponent):
        damage = self.attack_power + 8
        opponent.health -= damage
        print(f"{self.name} use holy strike for {damage} damage!")

    def special_ability_2(self, opponent):
        heal_amount = 30
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} uses Divine Shield and heals for {heal_amount} health!")


# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")
