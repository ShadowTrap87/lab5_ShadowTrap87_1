"""
Program Name: Dice Rolling Terms
Author: Kennett Aguilar-Zaldana
Purpose: You roll two dice, it shows the results, and prints out the matching 
term. It repeasts until the user stops.
Starter Code: None
Date: 02/14/26
"""

import random

play_again = "yes"

while play_again == "yes":
    die1 = random.randint (1, 6)
    die2 = random.randint (1, 6)
    total = die1 + die2

    print ("Dice one is: ",die1)
    print ("Dice two is: ",die2)
    print ("The total is: ",total)

    dice_roll = (die1, die2)

    if dice_roll == (1, 1):
        print ("Snake Eyes")
    elif dice_roll == (1, 2) or dice_roll == (2, 1):
        print ("Ace Caught a Deuce")
    elif dice_roll == (2, 2):
        print ("Little Joe from Kokomo")
    elif dice_roll == (1, 4) or dice_roll == (4, 1):
        print ("Little Phoebe")
    elif dice_roll == (2, 3) or dice_roll == (3, 2):
        print ("Little Phoebe")
    elif dice_roll == (3, 3):
        print ("Jimmy Hicks from the Sticks")
    elif dice_roll == (6, 1) or dice_roll == (1, 6):
        print ("Six Ace")
    elif dice_roll == (4, 4):
        print ("Eighter from Decatur")
    elif dice_roll == (3, 6) or dice_roll == (6, 3):
        print ("Nina from Pasadena")
    elif dice_roll == (4, 5) or dice_roll == (5, 4):
        print ("Nina from Pasadena")
    elif dice_roll == (5,5):
        print ("Puppy Paws")
    elif dice_roll == (6, 5) or dice_roll == (5, 6):
        print ("Six Five no Jive")
    elif dice_roll == (6, 6):
        print ("Boxcars")
    else:
        print ("")

    play_again = input("\nDo you want to roll again? (yes/no): ")

print ("Thanks for Playing")