"""character.py - the hero module.

Week 11 (Chapter 10 - Dictionaries): the hero's stats are now a DICTIONARY.
* create_character(name) -> asks the strength bonus, prints the created
  character + Attack Power, and RETURNS the character dictionary.
* check_level_up(character) -> when the hero's XP reaches the level threshold,
  levels up by UPDATING the dictionary by key.
Uses the standard-library math module for the growing level threshold.
"""

import math

def create_character(name):
    """Create the hero as a DICTIONARY: Strength 10 + a chosen bonus; Attack = Strength*2 + 1."""
    bonus = input("Choose a starting strength bonus (0-5): ")
    strength = 10 + int(bonus)
    attack = strength * 2 + 1
    character = {
        "name": name,
        "health": 100,
        "strength": strength,
        "attack": attack,
        "level": 1,
        "gold": 0,
        "magic": 0,
        "xp": 0,
    }
    print("Character created! Name: " + character["name"] + ", Health: " + str(character["health"]) + ", Strength: " + str(character["strength"]))
    print("Attack Power: " + str(character["attack"]))
    print()
    return character

def check_level_up(character):
    """If the hero's XP has reached this level's threshold, level up -- updating the dict by key."""
    threshold = int(100 * math.pow(character["level"], 1.5))
    if character["xp"] >= threshold:
        character["level"] = character["level"] + 1
        character["strength"] = character["strength"] + 5
        print("*** Level up! You are now level " + str(character["level"]) + " (Strength " + str(character["strength"]) + "). ***")
