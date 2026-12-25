# a few different funcs for each thing, main goal is keep this organised
# one file(?) dedicated to animated ascii, one focused on managing crops
# main goal for now is to make the crop farming work, coins, etc
import time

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
            row.append("|  |") # one |, then two spaces '  ' and then one | 
        farm.append(row)
    return farm

def show_farm(farm):
    print(*farm, sep="\n")
    # SHOW FARM IS GOING TO BE THE BARE ASCII NOTE NOTE NOTE
    # as in this is gonna show the raw farm list, and from there the user can select what crops to check on/water, AND THEN choose a different func (show_ascii prolly) that will pretty print UP TO A 3x3 situation

farm = init_farm()
show_farm(farm)
