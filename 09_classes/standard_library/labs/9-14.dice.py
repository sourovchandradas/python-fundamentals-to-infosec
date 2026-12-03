from random import randint

class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        return randint(1, self.sides)

# 6 side die
die = Die()
print("Rolling a 6-sided die:")
for _ in range(10):
    print(die.roll_die())

# 10 side die
die10 = Die(sides=10)
print("\nRolling a 10-sided die:")
for _ in range(10):
    print(die10.roll_die())

# 20 side die
print("\nRolling a 20-sided die:")
die20 = Die(sides=20)
for _ in range(10):
    print(die20.roll_die())
