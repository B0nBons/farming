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
                for col in range(length):
                    for row in range(width):
                        farm[col][row] = random.choice(crops)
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
                        print("Thank you for confirming! Please clarify in the next step if you would like to select a specific plot you'd like to plant something in!")
                        break
            except ValueError as e:
                print("Please type y (yes) or n (no)")

        if conf == "y":                  
            for row in farm:
                for crop in row:
                    if crop == "X":
                        pass 
    # pass fn bc thats gonna be a big logic chain

    # SHOW FARM IS GOING TO BE THE BARE ASCII NOTE NOTE NOTE
    # as in this is gonna show the raw farm list, and from there the user can select what crops to check on/water, AND THEN choose a different func (show_ascii prolly) that will pretty print UP TO A 3x3 situation




farm = init_farm()
show_farm(farm)
