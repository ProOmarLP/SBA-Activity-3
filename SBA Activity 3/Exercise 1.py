#1 store the sales
stores = [
    [2500, 3000, 2800, 3500],
    [4000, 4200, 3900, 4100],
    [1800, 2100, 2400, 2600]
]

#2 display all sales
for row in stores:
    for value in row:
        print(value)

#3 calcualate grand total
total = 0
for row in stores:
    for value in row:
        total += value
print("Total: $",total)

#4
average = 0

for line in stores:
    for sale in row:
        average += sale

print("Average: $",average /12)