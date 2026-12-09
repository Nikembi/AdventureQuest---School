import locations
import character as char
import monster
import os


XP_PER_MOVE = 50
SAVE_FILE = "savegame.txt"


def print_title():
    print("=" * 80)
    print(f"{'Adventure Quest':^80}")
    print("=" * 80)


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def draw_hud(character, row, col):
    """Print the full 80-column HUD, reading the hero's stats from the DICTIONARY."""
    print("=" * 80)
    print(" Adventure Quest")
    print(" Location: " + locations.location_name(row, col) + " (" + str(row) + ", " + str(col) + ")")
    print("=" * 80)
    print("| " + f"{'Name: ' + character['name']:<26}" + f"{'Health: ' + str(character['health']):<26}" + f"{'Strength: ' + str(character['strength']):<25}" + " |")
    print("| " + f"{'Level: ' + str(character['level']):<26}" + f"{'Gold: ' + str(character['gold']):<26}" + f"{'Magic: ' + str(character['magic']):<25}" + " |")
    print("=" * 80)
    print("| " + f"{'Available Commands:':<77}" + " |")
    print("| " + f"{'- Move: north (n), south (s), east (e), west (w)':<77}" + " |")
    print("| " + f"{'- Actions: pick up (p), drop (d), use (u)':<77}" + " |")
    print("| " + f"{'- Talk to someone (x)':<77}" + " |")
    print("| " + f"{'- Fight a monster (f)':<77}" + " |")
    print("| " + f"{'- Inventory: view inventory (i)':<77}" + " |")
    print("| " + f"{'- View Map (m)':<77}" + " |")
    print("| " + f"{'- Quest Log (j)':<77}" + " |")
    print("| " + f"{'- Quit the game (q)':<77}" + " |")
    print("=" * 80)


def show_inventory(inventory):
    print("=" * 80)
    print(f"{'Inventory':^80}")
    print("=" * 80)
    print("Inventory:")
    for item in inventory:
        print("- " + item)


def show_map(row, col, visited, inventory):
    print("=" * 80)
    print(f"{'World Map':^80}")
    print("=" * 80)

    # Each tile shows its first letter, and @ marks where the player is standing
    world = locations.world
    for r in range(len(world)):
        line = ""
        for c in range(len(world[r])):
            if r == row and c == col:
                line = line + "@ "
            else:
                line = line + world[r][c][0] + " "
        print(line)

    print("")
    print("Tiles explored: " + str(len(visited)) + " / 25")
    print("Recently explored: " + str(visited[-3:]))
    # sorted() gives back a sorted copy, so the real inventory keeps its order
    print("Carrying (" + str(len(inventory)) + "): " + ", ".join(sorted(inventory)))


def fight(foe, character, inventory):
    """Run a TURN-BASED battle. Each round: show health, ask for a choice, act,
    then let the monster strike back. Return True if the hero lives, False if not."""
    print("A wild " + foe.name + " appears! (Health: " + str(foe.health) + ")")
    while foe.is_alive() and character["health"] > 0:
        print("-- Your Health: " + str(character["health"]) + " | " + foe.name + " Health: " + str(foe.health) + " --")
        choice = input("Choose: (a)ttack, (d)efend, (p)otion, (f)lee: ").strip().lower()
        defending = False
        if choice == "a":
            foe.take_damage(character["attack"])
            print("You strike the " + foe.name + " for " + str(character["attack"]) + ". (" + foe.name + " Health: " + str(foe.health) + ")")
        elif choice == "d":
            defending = True
            print("You raise your guard.")
        elif choice == "p":
            if "Potion" in inventory:
                inventory.remove("Potion")
                character["health"] = character["health"] + 20
                if character["health"] > 100:
                    character["health"] = 100
                print("You drink a Potion and heal. (Your Health: " + str(character["health"]) + ")")
            else:
                print("You have no Potion!")
        elif choice == "f":
            print("You flee from the " + foe.name + "!")
            return True
        else:
            print("Invalid choice.")
        if foe.is_alive():
            damage = foe.power
            if defending:
                damage = damage // 2
            character["health"] = character["health"] - damage
            if character["health"] < 0:
                character["health"] = 0
            print("The " + foe.name + " hits you for " + str(damage) + ". (Your Health: " + str(character["health"]) + ")")
    if not foe.is_alive():
        character["gold"] = character["gold"] + foe.reward
        print("You defeated the " + foe.name + "! You found " + str(foe.reward) + " gold.")
        return True
    return False


def talk_to(npc, character, inventory, quests):
    """Give the NPC's quest, or complete it when you carry the item, or thank you."""
    print(npc["name"] + ": \"" + npc["intro"] + "\"")
    if npc["quest_id"] not in quests:
        quests[npc["quest_id"]] = {"name": npc["quest_name"], "status": "In Progress", "desc": npc["ask"]}
        print(npc["name"] + ": \"" + npc["ask"] + "\"")
        print("(New quest added: " + npc["quest_name"] + ")")
    elif quests[npc["quest_id"]]["status"] == "In Progress":
        if npc["item"] in inventory:
            inventory.remove(npc["item"])
            character["gold"] = character["gold"] + npc["reward"]
            quests[npc["quest_id"]]["status"] = "Completed"
            print(npc["name"] + ": \"" + npc["done"] + "\"")
            print("(Quest complete! +" + str(npc["reward"]) + " gold.)")
        else:
            print(npc["name"] + ": \"" + npc["ask"] + "\"")
            print("(You still need: " + npc["item"] + ")")
    else:
        print(npc["name"] + ": \"Thank you again, traveler.\"")


def character_block(character, row, col, inventory, quests, monsters, visited):
    """Build the text block that represents one saved game (as a list of lines)."""
    lines = []
    lines.append("Character")
    lines.append(character["name"] + "," + str(character["health"]) + "," + str(character["strength"]) + "," +
                 str(character["attack"]) + "," + str(character["level"]) + "," + str(character["gold"]) + "," +
                 str(character["magic"]) + "," + str(character["xp"]) + "," + str(row) + "," + str(col))
    lines.append("Inventory," + ",".join(inventory))
    lines.append("Quests")
    for qid in quests:
        quest = quests[qid]
        lines.append(quest["name"] + "," + quest["status"])
    lines.append("Monsters")
    for pos in monsters:
        foe = monsters[pos]
        lines.append(str(pos[0]) + "," + str(pos[1]) + "," + str(foe.health))
    lines.append("Visited")
    for tile in visited:
        lines.append(str(tile[0]) + "," + str(tile[1]))
    lines.append("ItemsAtLocation")
    for r in range(len(locations.world)):
        for c in range(len(locations.world[r])):
            tile_items = locations.location_items[r][c]
            if len(tile_items) > 0:
                lines.append(str(r) + "," + str(c) + "," + ",".join(tile_items))
    return "\n".join(lines)

def read_blocks():
    """Read every saved-game block from the file. Returns a list of text blocks.
    If there is no save file yet, catch the error and return an empty list."""
    try:
        with open(SAVE_FILE, "r") as f:
            text = f.read()
    except FileNotFoundError:
        return []
    blocks = []
    for block in text.split("---"):
        if block.strip() != "":
            blocks.append(block.strip())
    return blocks

def fresh_monsters():
    """Build the full monster roster, every monster at full health."""
    return {
        (0, 3): monster.Monster("Forest Goblin", 40, 5, 15),
        (2, 1): monster.Monster("Ruin Wraith", 60, 8, 25),
    }


def save_game(character, row, col, inventory, quests, monsters, visited):
    """Write this game to the save file, keeping any other saved characters."""
    blocks = read_blocks()
    kept = []
    for block in blocks:
        block_lines = block.split("\n")
        saved_name = block_lines[1].split(",")[0]
        if saved_name != character["name"]:
            kept.append(block)
    kept.append(character_block(character, row, col, inventory, quests, monsters, visited))
    with open(SAVE_FILE, "w") as f:
        f.write("\n---\n".join(kept))
        f.write("\n")


def load_game(name):
    """Find the saved game for this name and rebuild the FULL state. Return
    (character, row, col, inventory, quests, monsters, visited), or None."""
    for block in read_blocks():
        lines = block.split("\n")
        if len(lines) < 2 or lines[1].split(",")[0] != name:
            continue
        character = {}
        row = 0
        col = 0
        inventory = []
        quests = {}
        monsters = fresh_monsters()
        visited = []
        grid = []
        for r in range(len(locations.world)):
            grid_row = []
            for c in range(len(locations.world[r])):
                grid_row.append([])
            grid.append(grid_row)
        section = ""
        for line in lines:
            line = line.strip()
            if line == "":
                continue
            if line in ["Character", "Quests", "Monsters", "Visited", "ItemsAtLocation"]:
                section = line
            elif line.startswith("Inventory,"):
                for item in line.split(",")[1:]:
                    if item != "":
                        inventory.append(item)
            elif section == "Character":
                parts = line.split(",")
                character = {
                    "name": parts[0],
                    "health": int(parts[1]),
                    "strength": int(parts[2]),
                    "attack": int(parts[3]),
                    "level": int(parts[4]),
                    "gold": int(parts[5]),
                    "magic": int(parts[6]),
                    "xp": int(parts[7]),
                }
                row = int(parts[8])
                col = int(parts[9])
            elif section == "Quests":
                parts = line.split(",")
                quest_name = parts[0]
                status = parts[1]
                for pos in locations.npcs:
                    npc = locations.npcs[pos]
                    if npc["quest_name"] == quest_name:
                        quests[npc["quest_id"]] = {"name": quest_name, "status": status, "desc": npc["ask"]}
            elif section == "Monsters":
                parts = line.split(",")
                pos = (int(parts[0]), int(parts[1]))
                if pos in monsters:
                    monsters[pos].health = int(parts[2])
            elif section == "Visited":
                parts = line.split(",")
                visited.append((int(parts[0]), int(parts[1])))
            elif section == "ItemsAtLocation":
                parts = line.split(",")
                grid[int(parts[0])][int(parts[1])] = parts[2:]
        locations.location_items = grid
        return character, row, col, inventory, quests, monsters, visited
    return None


def play_game(character, row, col, inventory, quests, monsters, visited):
    # Main game loop. It keeps going until the player types q, which flips game_running to False.

    game_running = True

    while game_running:

        draw_hud(character, row, col)


        print(locations.describe(row, col))   # each tile prints its own description

        here = locations.items_here(row, col)
        if len(here) > 0:
            print("Items here: " + ", ".join(here))
        else:
            print("Items here: (none)")

        print("")

        raw = input("Enter your command: ")


        # Split the command into words, so "p gem" becomes verb "p" and item "Gem"

        words = raw.strip().split()

        if len(words) == 0:
            print("Please enter a command.")
        else:
            verb = words[0].lower()
            item = ""
            if len(words) > 1:
                item = words[1].title()

            if verb == "q":
                save_game(character, row, col, inventory, quests, monsters, visited)   # save on quit
                print("Game saved for " + character["name"] + " successfully!")
                print("Thank you for playing Adventure Quest!")
                game_running = False
            elif verb == "i":
                show_inventory(inventory)
            elif verb == "m":
                show_map(row, col, visited, inventory)
            elif verb == "n" or verb == "s" or verb == "e" or verb == "w":
                new_row, new_col = locations.try_move(verb, row, col)
                if new_row != row or new_col != col:
                    row = new_row
                    col = new_col
                    if (row, col) not in visited:
                        visited.append((row, col))
                    character["xp"] = character["xp"] + XP_PER_MOVE
                    char.check_level_up(character)
            elif (verb == "p" or verb == "d" or verb == "u") and item == "":
                print("Please name an item.")
            elif verb == "p":
                if len(words) > 1:
                    item = words[1].title()
                    here = locations.items_here(row, col)
                    if item in here:
                        here.remove(item)
                        inventory.append(item)
                        print("You picked up " + item + ".")
                    else:
                        print("There is no " + item + " here.")
            elif verb == "d":
                if item in inventory:
                    inventory.remove(item)
                    print(f"You dropped {item}.")
                else:
                    print(f"You don't have {item}.")
            elif verb == "u":
                if item in inventory:
                    print(f"You use the {item}.")
                else:
                    print(f"You don't have {item}.")
            elif verb == "j":   # quest log (journal)
                print("=" * 80)
                print("Quest Log".center(80))
                print("=" * 80)
                for key in quests:      # walk the dictionary by key
                    quest = quests[key] # each value is itself a dictionary
                    print("- " + quest["name"] + " [" + quest["status"] + "]: " + quest["desc"])
            elif verb == "x":   # talk to the NPC on this tile
                npc = locations.npc_here(row, col)
                if npc is not None:
                    talk_to(npc, character, inventory, quests)
                else:
                    print("There is no one here to talk to.")
            elif verb == "f":   # fight the monster on this tile
                foe = monsters.get((row, col))
                if foe is None:
                    print("There is nothing to fight here.")
                elif not foe.is_alive():
                    print("The " + foe.name + " is already defeated.")
                else:
                    survived = fight(foe, character, inventory)
                    if not survived:
                        print("You have fallen in battle...")
                        print("GAME OVER")
                        game_running = False
            else:
                print("Invalid command.")

        # No point pausing if they just quit
        if game_running:
            input("\nPress Enter to continue...")
            clear_screen()


print_title()
print("Welcome to Adventure Quest!")
print("")
print("In this mystical land, you will embark on a thrilling journey to find the Enchanted")
print("Castle, rescue allies, and rebuild communities. Along the way, you will encounter")
print("various challenges, meet different characters, and collect valuable resources.")
print("Good luck on your adventure!")
print("")


print("=" * 80)
print("| Main Menu:".ljust(80) + "|")
print("| 1. Start New Game".ljust(80) + "|")
print("| 2. Load Game".ljust(80) + "|")
print("| 3. Quit".ljust(80) + "|")
print("=" * 80)

choice = input("Please select an option: ")


# Send the player wherever they picked from the menu

if choice == "1":

    print_title()
    print("Create your Character!")
    print("")


    name = input("Enter your character's name: ")
    character = char.create_character(name)
    locations.initialize_world()
    quests = {}
    monsters = fresh_monsters()
    play_game(character, 0, 0, ["Food", "Water"], quests, monsters, [(0, 0)])

elif choice == "2":
    print_title()
    print("Load a Saved Game!")
    print()
    name = input("Enter your character's name: ")
    loaded = load_game(name)
    if loaded is None:
        print("No saved game found for " + name + ".")
    else:
        character, row, col, inventory, quests, monsters, visited = loaded
        print("Game loaded for " + name + " successfully!")
        print("Welcome back, " + name + "! Let's begin where you left off.")
        play_game(character, row, col, inventory, quests, monsters, visited)
elif choice == "3":
    print("Thank you for playing Adventure Quest!")
else:
    print("Invalid menu option.")
