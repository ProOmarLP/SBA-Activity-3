warehouse = [
    [15, 20, 10],
    [8, 25, 30],
    [40, 35, 18]
]

#1. display all stock
for row in warehouse:
    for value in row:
        print(value)
print()
#2. calculate the total inventory
total = 0
for row in warehouse:
    for value in row:
        total += value
print("Total: $",total)
print()

#3 more than 20

for row in warehouse:
    for value in row:
        if value >= 20:
            print(value)