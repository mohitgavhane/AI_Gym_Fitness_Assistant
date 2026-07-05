name = input("Enter Name: ")

pushups = int(input("Weekly Pushups: "))
squats = int(input("Weekly Squats: "))
calories = int(input("Calories Burned: "))

score = pushups + squats + (calories // 100)

print("\n===== WEEKLY FITNESS REPORT =====")
print("Name:", name)
print("Pushups:", pushups)
print("Squats:", squats)
print("Calories Burned:", calories)
print("Performance Score:", score)

if score < 100:
    print("Level: Beginner")
elif score < 300:
    print("Level: Intermediate")
else:
    print("Level: Advanced")