#survey
surveys = [
    [5, 4, 5, 3],
    [4, 5, 5, 4],
    [3, 4, 4, 5]
]

#1. display all surveys
for row in surveys:
    for value in row:
        print(value)
print()

#2. number of perfect
perfect = []
for row in surveys:
    for value in row:
        if value == 5:
            perfect.append(value)

print("Total Perfects: ", len(perfect))
print()
#3. calculate average
average = 0

for row in surveys:
    for value in row:
        average += value

print("Average Score:",average /12)