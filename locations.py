# The 5x5 map. world[row][col] gives the name of that spot.

world = [
    ["Uncharted Territory", "Haunted Forest", "Mystical City", "Haunted Forest", "Uncharted Territory"],
    ["Abandoned Village", "Uncharted Territory", "Magical Spring", "Uncharted Territory", "Forest Camp"],
    ["Mystical City", "Ancient Ruins", "Enchanted Castle", "Ancient Ruins", "Mystical City"],
    ["Forest Camp", "Uncharted Territory", "Magical Spring", "Uncharted Territory", "Abandoned Village"],
    ["Uncharted Territory", "Haunted Forest", "Mystical City", "Abandoned Village", "Uncharted Territory"],
]
location_items = [
    [[], ["Torch", "Herbs"], ["Scroll", "Potion"], ["Torch", "Herbs"], []],
    [["Bread", "Rope"], [], ["Crystal", "Elixir"], [], ["Tent", "Firewood"]],
    [["Scroll", "Potion"], ["Relic", "Coin"], ["Key", "Crown"], ["Relic", "Coin"], ["Scroll", "Potion"]],
    [["Tent", "Firewood"], [], ["Crystal", "Elixir"], [], ["Bread", "Rope"]],
    [[], ["Torch", "Herbs"], ["Scroll", "Potion"], ["Bread", "Rope"], []],
]


def location_name(row, col):
    return world[row][col]


def items_here(row, col):
    """Return the list of items lying at this location (an empty list if none)."""
    return location_items[row][col]


# People standing at certain tiles -- a DICTIONARY keyed by a (row, col) tuple.
# Each value is itself a dictionary: the NPC's name and what they say.
npcs = {
    (0, 1): {"name": "Wandering Hermit", "dialogue": "The Haunted Forest hides more than shadows."},
    (1, 0): {"name": "Village Elder", "dialogue": "Return our Relic from the Ancient Ruins and we are in your debt."},
    (2, 2): {"name": "Castle Guard", "dialogue": "None pass to the Enchanted Castle without the Crown."},
}

def npc_here(row, col):
    """Return the NPC dictionary at this tile, or None if no one is here."""
    return npcs.get((row, col))


# Take one step if there's room, otherwise explain why not.
# Hands back the row and col either way, so the caller can tell if we moved.

def try_move(direction, row, col):
    if direction == "n":
        if row > 0:
            row = row - 1
        else:
            print("You cannot move further north.")
    elif direction == "s":
        if row < 4:
            row = row + 1
        else:
            print("You cannot move further south.")
    elif direction == "e":
        if col < 4:
            col = col + 1
        else:
            print("You cannot move further east.")
    elif direction == "w":
        if col > 0:
            col = col - 1
        else:
            print("You cannot move further west.")
    return row, col
