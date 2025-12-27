# size: 2x4
ROWS = 2
COLS = 4

# survival points
points = 15

# Items: (symbol, value)
items = [
    ("F", 5),   # Food
    ("W", 4),   # Water
    ("K", 3),   # Knife
    ("M", 2),   # Medkit
    ("R", 1),   # Rope
    ("L", 2),   # Lamp
    ("C", 3),   # Compass
    ("B", 4)    # Blanket
]

inventory = [["." for _ in range(COLS)] for _ in range(ROWS)]

item_index = 0

# Fill inventory
for i in range(ROWS):
    for j in range(COLS):
        if item_index < len(items):
            symbol, value = items[item_index]
            inventory[i][j] = symbol
            points += value
            item_index += 1

# final points
if points > 0:
    print("Final survival points:", points)
else:
    print("Survival failed. Points:", points)

# Print inventory
print("\nInventory:")
for row in inventory:
    print(" ".join(row))
