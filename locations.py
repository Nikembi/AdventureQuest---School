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


def initialize_world():
    """Print the world grid when a new game starts (doesn't touch location_items)."""
    location_count = len(world) * len(world[0])

    print("Initializing game world...")
    print("Row 0:", world[0])
    print("Row 1:", world[1])
    print("Row 2:", world[2])
    print("Row 3:", world[3])
    print("Row 4:", world[4])
    print(f"Game world ready. {location_count} locations loaded.")
    print("")


def location_name(row, col):
    return world[row][col]


def items_here(row, col):
    """Return the list of items lying at this location (an empty list if none)."""
    return location_items[row][col]


descriptions = {
    "Uncharted Territory": "Mist swallows the land here; only the brave or the lost wander this far.",
    "Haunted Forest": "Twisted trees claw at the sky, and something rustles just out of sight.",
    "Mystical City": "Spires of glass and light rise overhead, humming with old magic.",
    "Abandoned Village": "Empty cottages lean in the wind; the hearths have long gone cold.",
    "Forest Camp": "A ring of tents and a dying fire mark a camp someone left in a hurry.",
    "Magical Spring": "Clear water glows faintly, and the air tastes of silver and calm.",
    "Ancient Ruins": "Fallen columns and worn carvings whisper of a kingdom lost to time.",
    "Enchanted Castle": "Great gates of enchanted stone tower above you, warm with a strange power.",
}

def describe(row, col):
    """Return the description for this tile. The starting tile keeps its own welcome;
    every other tile looks its description up by room name in the descriptions dict."""
    if row == 0 and col == 0:
        return "Welcome! You stand at the edge of the Uncharted Territory, where danger and opportunity lurk at every turn. Your journey to the Enchanted Castle begins here. To the east lies an Abandoned Village shrouded in mystery, and to the south, a Haunted Forest beckons with eerie silence."
    return descriptions[world[row][col]]


# People standing at certain tiles -- a DICTIONARY keyed by a (row, col) tuple.
# A quest is completed by bringing its "item" back to the NPC.
npcs = {
    (0, 1): {
        "name": "Wandering Hermit",
        "intro": "The Haunted Forest hides more than shadows, traveler.",
        "quest_id": "herbs",
        "quest_name": "The Hermit's Remedy",
        "ask": "Bring me Herbs from the Haunted Forest and I will reward you.",
        "item": "Herbs",
        "reward": 20,
        "done": "These Herbs will cure my ailment. Bless you, traveler.",
    },
    (1, 0): {
        "name": "Village Elder",
        "intro": "Our village has suffered since the Relic was lost.",
        "quest_id": "relic",
        "quest_name": "The Lost Relic",
        "ask": "Return the Relic from the Ancient Ruins and we are in your debt.",
        "item": "Relic",
        "reward": 50,
        "done": "The Relic, at last! The village is forever in your debt.",
    },
    (2, 2): {
        "name": "Castle Guard",
        "intro": "None pass to the Enchanted Castle without proof of worth.",
        "quest_id": "crown",
        "quest_name": "The Castle's Crown",
        "ask": "Bring me the Crown from the Enchanted Castle to prove yourself.",
        "item": "Crown",
        "reward": 75,
        "done": "The Crown! You have proven yourself. The castle is open to you.",
    },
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
