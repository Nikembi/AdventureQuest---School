import locations
import character as char
import os


XP_PER_MOVE = 50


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
    print("| " + f"{'- Inspect the area (x)':<77}" + " |")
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

menu_choice = input("Please select an option: ")


# Send the player wherever they picked from the menu

if menu_choice == "1":

    print_title()
    print("Create your Character!")
    print("")


    inventory = ["Food", "Water"]


    name = input("Enter your character's name: ")
    character = char.create_character(name)   # the hero is now a DICTIONARY


    row = 0
    col = 0
    visited = [(0, 0)]
    quests = {   # a DICTIONARY of quests; each value is a dictionary
        "relic": {"name": "The Lost Relic", "status": "active", "desc": "Return the Relic to the Village Elder."},
        "crown": {"name": "The Castle's Crown", "status": "active", "desc": "Bring the Crown to the Castle Guard."},
    }

    location_count = len(locations.world) * len(locations.world[0])

    print("Initializing game world...")
    print("Row 0:", locations.world[0])
    print("Row 1:", locations.world[1])
    print("Row 2:", locations.world[2])
    print("Row 3:", locations.world[3])
    print("Row 4:", locations.world[4])
    print(f"Game world ready. {location_count} locations loaded.")
    print("")


    # Main game loop. It keeps going until the player types q, which flips game_running to False.

    game_running = True

    while game_running:

        draw_hud(character, row, col)


        if row == 0 and col == 0:
            print(f"Welcome, {character['name']}! You stand at the edge of the Uncharted Territory, where danger and opportunity lurk at every turn. Your journey to the Enchanted Castle begins here. To the east lies an Abandoned Village shrouded in mystery, and to the south, a Haunted Forest beckons with eerie silence.")
        else:
            print("Descriptions coming soon.")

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
                game_running = False
                print("Thank you for playing Adventure Quest!")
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
            elif verb == "x":   # inspect
                npc = locations.npc_here(row, col)   # look up the NPC on this tile
                if npc is not None:                  # .get returned a dict -- someone is here
                    print(npc["name"] + ": \"" + npc["dialogue"] + "\"")
                else:
                    print("There is no one here to inspect.")
            elif verb == "j":   # quest log (journal)
                print("=" * 80)
                print("Quest Log".center(80))
                print("=" * 80)
                for key in quests:      # walk the dictionary by key
                    quest = quests[key] # each value is itself a dictionary
                    print("- " + quest["name"] + " [" + quest["status"] + "]: " + quest["desc"])
            else:
                print("Invalid command.")

        # No point pausing if they just quit
        if game_running:
            input("\nPress Enter to continue...")
            clear_screen()

elif menu_choice == "2":
    print("Feature Under Construction.")
elif menu_choice == "3":
    print("Thank you for playing Adventure Quest!")
else:
    print("Invalid menu option.")
