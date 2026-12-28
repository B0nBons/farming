# a few different funcs for each thing, main goal is keep this organised
# one file(?) dedicated to animated ascii, one focused on managing crops
# main goal for now is to make the crop farming work, coins, etc
import time
import random
from colorama import init, Fore, Style

def init_farm(width=20, length=10):
    # keyargs w preassigned vals in case user give bad input for size? honestly its just for backup
    # forget it we are NOTT doing saves
    while True:
        try:
            width = int(input("How wide should your farm be? ")) # width is horizontal usually
            length = int(input("And how long should your farm be? "))
            if width <= 0 or length <= 0:
                print("Your farm cannot have 0 as a dimension!")
            else:
                break
        except ValueError as e: # probably check if theres another err that can run bc of this
            print("Please enter in a numerical value that is above zero (5, 24, etc.)")
    # commenting alot bc this will prolly become complicated

    farm = []
    for i in range(length):
        row = []
        for x in range(width):
            row.append("X") # one |, then two spaces with whatever fruit or plant is in it'  ' and then one | 
            # ok i realised this convention makes NO sense, so instead were gonna use same logic that was used for mazegen
        farm.append(row)
    
    # adding in option to start with randomized plants
    while True:
        try:
            conf = input("...Does your farm already have plants seeded, or would you be starting anew? (y/n) ").strip().lower()
            if conf not in ["y", "n"]:
                raise ValueError
            
            if conf == "y":
                crops = ["O", "R", "D", "T"] # yeah idk what other crops to add, so were only doing these flowers
                # idrk if we should ask how many rand crops should be added, so for now well assume that all will be seeded
                for row in range(length):
                    for col in range(width):
                        farm[row][col] = random.choice(crops)
                print("(Your farm will start filled with plants)")
                break

            elif conf == "n":
                print("(Your farm will start empty)")
                break
                
        except ValueError:
            print("Please follow the instructions!")

    return farm

    # CONVENTIONS FOR THE FRUIT/PLANTS LIST OF LISTS
    # X = no crop/plant
    # --------------------- im lowkey just trying to figure out general crops everyone likes
    # O = orchid (probably a moth orchid?)
    # R = rose (duh), probably can be in lots of colours, but well see how i figure out showing the ascii
    # D = daisy
    # T = tulip


def show_farm(farm):
    for row in farm:
        for crop in row:
            if crop == "X":
                print("|   |", end="")
            elif crop == "O":
                print("| O |", end="")
            elif crop == "R":
                print("| R |", end="")
            elif crop == "T":
                print("| T |", end="")
            # literally forgot about daisys, bug solved
            elif crop == "D":
                print("| D |", end="")

        print("\n")

def place_crop(farm, all, row=None,col=None):
    # all is if that user wants to just select EVERY crop
    conf = "n"
    # just in case bc all wont always be evaluated
    if all == True:
        while True:
            try:
                conf = input("Are you sure you would like to select a specific plant for each plot? This may take a few minutes. (y/n) ").strip().lower()
                if conf not in ["y","n"]:
                    raise ValueError
                else:
                    if conf == "y":
                        print("Thank you for confirming! The planting process will now initialize.")
                        break
                    elif conf == "n":
                        print("Thank you for confirming! The UI will now initialize.") # for simplicity reasons, not going to prompt again if they wanna only do one plot, just gonna have to NOTE NOTE NOTE that they need to be prompted w True/False for all and passed as an arg
                        break
                        # NOTE perhaps find a better way to do this, feel like its too many confirmations and such
            except ValueError as e:
                print("Please type y (yes) or n (no)")

        if conf == "y":                  
            for row in range(len(farm)):
                for col in range(len(farm[row])):
                    if farm[row][col] == "X":
                        while True:
                            try:
                                # idk if crops are gonna have any prices whatsoever, so for keeping game relaxing, no money
                                print("Currently, you possess an abundance of Orchid (O), Rose (R), Daisy (D), and Tulip (T) seeds. You may also choose to omit planting anything on this plot (X).")
                                plant = input(f"What would you like to plant at row {row + 1}, column {col + 1}? This plot is currently empty. Please selecet from the provided plants above.").upper().strip()
                                if plant not in ["O", "R", "T", "D"]:
                                    if plant == "X":
                                        print("No plant will be planted in this spot.")
                                        break
                                    else:
                                        print("Please select one of the provided choices!")
                                elif plant == "O":
                                    print(f"An orchid has been planted in row {row + 1}, and column {col + 1}")
                                    farm[row][col] = "O"
                                    break
                                elif plant == "R":
                                    print(f"A rose has been planted in row {row + 1}, and column {col + 1}")
                                    farm[row][col] = "R"
                                    break
                                elif plant == "T":
                                    print(f"A tulip has been planted in row {row + 1}, and column {col + 1}")
                                    farm[row][col] = "T"
                                    break
                                elif plant == "D":
                                    print(f"A daisy has been planted in row {row + 1}, and column {col + 1}")
                                    farm[row][col] = "D"
                                    break
                            except KeyboardInterrupt:
                                print("Ending setup.")
                                break

        elif conf == "n":
            while True:
                try: 
                    if row == None or col == None:
                        print("Please state which row and column you would like to plant something in.")
                        row = int(input("Row: ")) - 1
                        col = int(input("Column: ")) - 1
                    if row < 0 or row >= len(farm) or col < 0 or col >= len(farm[0]):
                        print("That plot location... Doesn't exist. Please select a plot within the bounds of your farm.")
                        col = None
                        row = None
                        continue # less niche but still nice cont reference :)
                    if farm[row][col] != "X":
                        print("There is already a plant there! You can remove it though...")
                        rep_conf = input("Would you like to remove the plant, and replace it with a new one? (y/n) ").strip().lower()
                        if rep_conf == "n":
                            print("The plant will be left alone.")
                            break
                        elif rep_conf != "y":
                            print("Please type Y (yes) or N (no)")
                            continue
                    while True:
                        print("You possess an abundance of Orchid (O), Rose (R), Daisy (D), and Tulip (T) seeds. You may also remove a flower from its plot (X).")
                        plant = input(f"What plant would you like to seed at row {row + 1}, column {col + 1}? ").upper().strip() # i hate upper strip, feels so weird

                        if plant not in ["O", "R", "D", "T"]:
                            if plant == "X":
                                print("The plant shall be removed.")
                                farm[row][col] = "X"
                                break
                            else:
                                print("Please select one of the provided choices!")
                        
                        elif plant == "O":
                            print(f"An orchid has been planted in row {row + 1}, and column {col + 1}")
                            farm[row][col] = "O"
                            break
                        elif plant == "R":
                            print(f"A rose has been planted in row {row + 1}, and column {col + 1}")
                            farm[row][col] = "R"
                            break
                        elif plant == "D":
                            print(f"A daisy has been planted in row {row + 1}, and column {col + 1}")
                            farm[row][col] = "D"
                            break
                        elif plant == "T":
                            print(f"A tulip has been planted in row {row + 1}, and column {col + 1}")
                            farm[row][col] = "T"
                            break
                    break
                except ValueError: # only err i can think of, considering theres one int statement
                    print("Please enter a valid number.")
                    row = None
                    col = None


                        # i feel like i complicated this way more than it had to be
                        # maybe find a way to not do that NOTE
                        # ok so i just realised i dont have to be spamming try/except, but its too late                        

    # SHOW FARM IS GOING TO BE THE BARE ASCII NOTE NOTE NOTE
    # as in this is gonna show the raw farm list, and from there the user can select what crops to check on/water, AND THEN choose a different func (show_ascii prolly) that will pretty print UP TO A 3x3 situation

def show_ascii(farm, row, start): # its just gonna be 1x3, since idk how to properly layer each ascii correctly
    # this might be worse than the crop part of this, top 10 worst ideas ive had
    global last_growth
    global grown
    if time.time() - last_growth >= 600:
        grown += 1
        last_growth = time.time()

    petals = { # were gonna make it so that if observing is 8x10 (for ex), and leave 1 row of air on top as buffer room, then use rand for stem height so it differs per plant
        "R" : [r" __ (@) __ ",
               r" \_\ | /_/ ",
               r"   < | >   "], # is it the best rose? totally no. is it the best i could do? yea
        "T" : [r"   /^^^\   ",
               r"  |     |  ",
               r"   \   /   "],
        "D" : [r"   _(~)_   ",
               r"  (_ o _)  ",
               r"    (~)    "], # yeah this one is at least less ugly than the tulip
        "O" : [r"  _.-^-._  ",
               r" (  (v)  ) ",
               r"  '-/ \-'  "] # this is so ugly pls dont kill me
    } # it is a 3 (row) by 11 (col) flower for each, stems are also gonna have to be modular so thats gonna be awesome
    # had to add raw formatting bc otherwise it errors
    # had to edit them bc formatting was off and kinda ugly
    row -= 1
    start -= 1
    if row < 0 or row >= len(farm):
        print("That is out of bounds!")
        return False
    if start < 0 or start >= len(farm[row]):
        print("That is out of bounds!")
        return False
    plants = []
    for col in range(start, start + 3):
        if col < len(farm[row]):
            plants.append(farm[row][col])
        else:
            plants.append("X")

    for i in range(3):
        for crop in plants:
            if crop == "X":
                print(" " * 11, end="   ") # 3 spaces, 11 total on plant
            else:
                print(petals[crop][i],end="   ")
        print("\n")

    for i in range(grown):
        for crop in plants:
            if crop == "X":
                print(" " * 11, end="   ")
            else:
                print("     |     ", end="   ") # probably good???
        print("\n")

    for crop in plants:
        print(f"|- - - {crop} - -|", end="   ")
    print("\n")

    

def main():
    global last_growth
    global grown
    last_growth = time.time()
    grown = 0
    farm = init_farm()
    while True:
        print("Type 1 to view farm\nType 2 to observe plants\nType 3 to plant or remove crops\n Type 4 to quit ")
        choice = input("What would you like to do? ")
        if choice == "1":
            show_farm(farm)
        elif choice == "2":
            while True:
                try:
                    row = int(input("Row: "))
                    col = int(input("Col: "))
                    show_ascii(farm, row, col)
                    break
                except ValueError:
                    print("You need to type a number, like 1, 2, 3, or 4!")
        elif choice == "3":
            place_crop(farm, False)
        elif choice == "4":
            print("Bye!!!")
            break # genearrtional lock in

main()