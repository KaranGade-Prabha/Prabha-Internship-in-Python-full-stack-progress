"""
MODULE 07: LOOPS
"""

# for loop
for fruit in ["apple", "banana", "mango"]:
    print(fruit)

# range(start, stop, step)
for number in range(1, 6):
    print(number, end=" ")
print()

# while loop
count = 1
while count <= 3:
    print("Count:", count)
    count += 1

# break, continue and pass
for number in range(1, 8):
    if number == 2:
        continue
    if number == 6:
        break
    print(number)

if True:
    pass  # Placeholder for code to be added later.

# Loop else runs when the loop finishes without break.
for number in range(3):
    print("Checking:", number)
else:
    print("Loop completed normally")

# Nested loops and enumerate()
for row in range(1, 3):
    for column in range(1, 3):
        print(f"Row {row}, Column {column}")

names = ["Asha", "Ravi", "Neha"]
for index, person in enumerate(names, start=1):
    print(index, person)
