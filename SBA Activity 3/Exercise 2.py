#salaries
salaries = [
    [5000, 5200, 5100],
    [4800, 4950, 5050],
    [6000, 6100, 6200]
]

#1. display all salaries
for row in salaries:
    for value in row:
        print(value)

print()

#2. highest salary
largest = salaries[0][0]

for row in salaries:
    for value in row:
        if value > largest:
            largest = value
print("Largest =", largest)
print()

#3. lowest salary
lowest = salaries[0][0]

for row in salaries:
    for value in row:
        if value < lowest:
            lowest = value
print("Lowest =", lowest)
