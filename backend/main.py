import os

while True:

    print("\n===== AI GYM FITNESS ASSISTANT =====")
    print("1. BMI Calculator")
    print("2. Diet Recommendation")
    print("3. Calorie Tracker")
    print("4. Workout History")
    print("5. Weekly Report")
    print("6. Gym Buddy")
    print("7. Performance Graph")
    print("8. Pushup Counter")
    print("9. Squat Counter")
    print("10. Pose Detection")
    print("11. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        os.system("python backend/bmi_calculator.py")

    elif choice == "2":
        os.system("python backend/diet_recommender.py")

    elif choice == "3":
        os.system("python backend/calorie_tracker.py")

    elif choice == "4":
        os.system("python backend/workout_history.py")

    elif choice == "5":
        os.system("python backend/weekly_report.py")

    elif choice == "6":
        os.system("python backend/gym_buddy.py")

    elif choice == "7":
        os.system("python backend/performance_graph.py")

    elif choice == "8":
        os.system("python backend/pushup_counter.py")

    elif choice == "9":
        os.system("python backend/squat_counter.py")

    elif choice == "10":
        os.system("python backend/pose_detection.py")

    elif choice == "11":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")