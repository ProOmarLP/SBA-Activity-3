#prices
prices =[
    [12.50, 18.75, 20.00],
    [30.00, 25.50, 40.25],
    [8.99, 10.99, 14.99]
]

#1. display prices
for row in prices:
    for value in row:
        print(value, end="\t")
    print()

#2. most expesnsive
most = prices[0][0]

for row in prices:
    for value in row:
        if value > most:
            most = value
print("Most expensive: ", most)
print()

#3. least expensive
least = prices[0][0]

for row in prices:
    for value in row:
        if value < least:
            least = value
print("Least expensive: ", least)
print()

#4. calculate total
total = 0
for row in prices:
    for value in row:
        total += value
print(f"Total: ${total:.2f}")