import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="AI Gym Fitness Assistant",
    page_icon="🏋️",
    layout="wide"
)

st.title("🏋️ AI Gym Fitness Assistant")

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Select Module",
    [
        "Home",
        "BMI Calculator",
        "Diet Recommendation",
        "Calorie Tracker",
        "Workout History",
        "Weekly Report",
        "Gym Buddy",
        "Performance Graph"
    ]
)

if page == "Home":
    st.header("Welcome to AI Gym Fitness Assistant")
    st.write("Your personal AI-powered fitness companion.")

elif page == "BMI Calculator":

    st.header("BMI Calculator")

    weight = st.number_input(
        "Enter Weight (kg)",
        min_value=1.0,
        value=70.0
    )

    height = st.number_input(
        "Enter Height (m)",
        min_value=0.5,
        value=1.75
    )

    if st.button("Calculate BMI"):

        bmi = weight / (height ** 2)

        st.success(f"BMI = {bmi:.2f}")

        if bmi < 18.5:
            st.warning("Category: Underweight")

        elif bmi < 25:
            st.success("Category: Normal Weight")

        elif bmi < 30:
            st.warning("Category: Overweight")

        else:
            st.error("Category: Obese")

elif page == "Diet Recommendation":

    st.header("Diet Recommendation")

    goal = st.selectbox(
        "Select Goal",
        ["Weight Loss", "Weight Gain", "Maintain Weight"]
    )

    if st.button("Generate Diet Plan"):

        if goal == "Weight Loss":

            st.subheader("Diet Plan")

            st.write("Breakfast")
            st.write("- Oats")
            st.write("- Green Tea")

            st.write("Lunch")
            st.write("- Chapati")
            st.write("- Dal")
            st.write("- Salad")

            st.write("Dinner")
            st.write("- Soup")
            st.write("- Vegetables")

        elif goal == "Weight Gain":

            st.subheader("Diet Plan")

            st.write("Breakfast")
            st.write("- Milk")
            st.write("- Banana")
            st.write("- Peanut Butter")

            st.write("Lunch")
            st.write("- Rice")
            st.write("- Paneer")
            st.write("- Dal")

            st.write("Dinner")
            st.write("- Chapati")
            st.write("- Eggs")
            st.write("- Vegetables")

        else:

            st.subheader("Diet Plan")

            st.write("Breakfast")
            st.write("- Oats")
            st.write("- Milk")

            st.write("Lunch")
            st.write("- Rice")
            st.write("- Dal")

            st.write("Dinner")
            st.write("- Chapati")
            st.write("- Vegetables")
elif page == "Calorie Tracker":

    st.header("Calorie Tracker")

    foods = {
        "Banana": 105,
        "Apple": 95,
        "Rice": 206,
        "Chapati": 120,
        "Egg": 78,
        "Milk": 150,
        "Paneer": 265
    }

    selected_foods = st.multiselect(
        "Select Foods Consumed",
        list(foods.keys())
    )

    if st.button("Calculate Calories"):

        total = 0

        for food in selected_foods:
            total += foods[food]

        st.success(f"Total Calories: {total}")
elif page == "Workout History":

    st.header("Workout History")

    response = requests.get(
        "http://127.0.0.1:8000/workouts"
    )

    data = response.json()

    if len(data["workouts"]) > 0:

        df = pd.DataFrame(
            data["workouts"],
            columns=[
                "ID",
                "Name",
                "Pushups",
                "Squats"
            ]
        )

        st.dataframe(df)
delete_id = st.number_input(
    "Enter Workout ID to Delete",
    min_value=1,
    step=1
)

if st.button("Delete Workout"):

    response = requests.delete(
        f"http://127.0.0.1:8000/delete_workout/{delete_id}"
    )

    if response.status_code == 200:
        st.success("Workout Deleted Successfully!")
        st.rerun()
    else:
        st.error("Unable to Delete Workout")
    else:
        st.warning("No workout records found.")

    name = st.text_input("Enter Your Name")

    pushups = st.number_input(
        "Pushups Completed",
        min_value=0,
        value=20
    )

    squats = st.number_input(
        "Squats Completed",
        min_value=0,
        value=15
    )

    if st.button("Save Workout"):

        response = requests.post(
            "http://127.0.0.1:8000/save_workout",
            params={
                "name": name,
                "pushups": pushups,
                "squats": squats
            }
        )

        if response.status_code == 200:
            st.success("Workout Saved Successfully!")
        else:
            st.error("Failed to Save Workout")

    if st.button("Generate Workout Report"):

        score = pushups + squats + 50

        st.subheader("Workout Report")

        st.write(f"Pushups: {pushups}")
        st.write(f"Squats: {squats}")
        st.write(f"Fitness Score: {score}")

        if score > 100:
            st.success("Performance: Advanced")
        elif score > 70:
            st.warning("Performance: Intermediate")
        else:
            st.error("Performance: Beginner")

elif page == "Weekly Report":

    st.header("Weekly Fitness Report")

    name = st.text_input("Enter Name")

    pushups = st.number_input(
        "Weekly Pushups",
        min_value=0,
        value=100
    )

    squats = st.number_input(
        "Weekly Squats",
        min_value=0,
        value=100
    )

    calories = st.number_input(
        "Calories Burned",
        min_value=0,
        value=1000
    )

    if st.button("Generate Weekly Report"):

        score = (pushups + squats + calories) // 3

        st.subheader("Report")

        st.write(f"Name: {name}")
        st.write(f"Pushups: {pushups}")
        st.write(f"Squats: {squats}")
        st.write(f"Calories Burned: {calories}")
        st.write(f"Performance Score: {score}")

        if score > 500:
            st.success("Level: Advanced")
        elif score > 250:
            st.warning("Level: Intermediate")
        else:
            st.error("Level: Beginner")

elif page == "Gym Buddy":
    st.header("Gym Buddy")
elif page == "Performance Graph":

    import pandas as pd

    st.header("Performance Graph")

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    pushups = [20, 25, 30, 35, 40, 45, 50]

    data = pd.DataFrame(
        {
            "Pushups": pushups
        },
        index=days
    )

    st.line_chart(data)
    