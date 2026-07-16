from fastapi import FastAPI
import sqlite3

app = FastAPI()


# Create database and table automatically
def init_db():
    conn = sqlite3.connect("fitness.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            pushups INTEGER,
            squats INTEGER
        )
    """)

    conn.commit()
    conn.close()


# Run when API starts
init_db()


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Gym Fitness Assistant API"
    }


@app.get("/bmi")
def bmi(weight: float, height: float):

    bmi_value = weight / (height ** 2)

    if bmi_value < 18.5:
        category = "Underweight"
    elif bmi_value < 25:
        category = "Normal Weight"
    elif bmi_value < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return {
        "BMI": round(bmi_value, 2),
        "Category": category
    }


@app.post("/save_workout")
def save_workout(name: str, pushups: int, squats: int):

    conn = sqlite3.connect("fitness.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO workouts(name, pushups, squats)
        VALUES (?, ?, ?)
        """,
        (name, pushups, squats)
    )

    conn.commit()
    conn.close()

    return {"message": "Workout Saved Successfully"}


@app.get("/workouts")
def get_workouts():

    conn = sqlite3.connect("fitness.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM workouts")
    data = cursor.fetchall()

    conn.close()

    return {
        "workouts": data
    }


@app.delete("/delete_workout/{id}")
def delete_workout(id: int):

    conn = sqlite3.connect("fitness.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM workouts WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return {
        "message": "Workout Deleted Successfully"
    }