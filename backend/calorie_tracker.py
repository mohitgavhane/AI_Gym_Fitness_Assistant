foods = {
    "banana": 105,
    "apple": 95,
    "rice": 200,
    "chapati": 120,
    "egg": 78,
    "milk": 150,
    "paneer": 265
}

total = 0

print("Available Foods:")
for food in foods:
    print("-", food)

print("\nType 'done' when finished.\n")

while True:

    item = input("Enter food: ").lower()

    if item == "done":
        break

    if item in foods:
        total += foods[item]
        print(f"{item} added.")
    else:
        print("Food not found.")

print("\nTotal Calories:", total)