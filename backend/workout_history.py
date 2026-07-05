pushups = int(input("Enter Pushups Completed: "))
squats = int(input("Enter Squats Completed: "))

score = (pushups * 2) + (squats * 3)

print("\n----- WORKOUT REPORT -----")
print("Pushups:", pushups)
print("Squats:", squats)
print("Fitness Score:", score)

if score < 50:
    print("Performance: Beginner")
elif score < 100:
    print("Performance: Intermediate")
else:
    print("Performance: Advanced")