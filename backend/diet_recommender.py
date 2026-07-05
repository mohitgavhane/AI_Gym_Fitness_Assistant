print("AI Diet Recommendation System")
print()

goal = input(
    "Enter Goal (loss/gain/maintain): "
).lower()

print("\nRecommended Diet Plan\n")

if goal == "loss":

    print("Breakfast:")
    print("- Oats")
    print("- Green Tea")
    print("- Apple")

    print("\nLunch:")
    print("- Brown Rice")
    print("- Dal")
    print("- Salad")

    print("\nDinner:")
    print("- Chapati")
    print("- Vegetables")

elif goal == "gain":

    print("Breakfast:")
    print("- Milk")
    print("- Banana")
    print("- Peanut Butter")

    print("\nLunch:")
    print("- Rice")
    print("- Paneer")
    print("- Dal")

    print("\nDinner:")
    print("- Chapati")
    print("- Eggs")
    print("- Vegetables")

else:

    print("Breakfast:")
    print("- Oats")
    print("- Milk")

    print("\nLunch:")
    print("- Rice")
    print("- Dal")

    print("\nDinner:")
    print("- Chapati")
    print("- Vegetables")