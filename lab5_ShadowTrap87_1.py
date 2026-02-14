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
    