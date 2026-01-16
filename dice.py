import random

#print("\u26CF Dice Roller \u26CF")
#print(" \u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518 ")
#  ● ┌ ─ ┐ │ └ ┘ 

"┌─────────┐"
"│         │"
"│         │"
"│         │"
"└─────────┘"

dice_art = {
    1: ("┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"), 

    2: ("┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘"),

    3: ("┌─────────┐",
        "│ ●       │",
        "│    ●    │",
        "│       ● │",
        "└─────────┘"),

    4: ("┌─────────┐",
        "│ ●    ●  │",
        "│         │",
        "│ ●    ●  │",
        "└─────────┘"),

    5: ("┌─────────┐",
        "│ ●    ●  │",
        "│    ●    │",
        "│ ●    ●  │",
        "└─────────┘"),

    6: ("┌─────────┐",
        "│ ●    ●  │",
        "│ ●    ●  │",
        "│ ●    ●  │",
        "└─────────┘")
}

dice = [1, 2, 3, 4, 5, 6]
total_rolls = 0
number_of_dice = int(input("How many dice would you like to roll? "))

for die in range(number_of_dice):
 dice.append(random.randint(1, 6))

#for die in range(number_of_dice):
#  for line in dice_art.get(dice[die]):
#    print(line )

for line in range(5):
  for die in dice:
    print(dice_art.get(die)[line], end=" ")   #print all dice line by line  
  print()

for die in dice :
   total_rolls += die
print(f" total: {total_rolls}")