import sqlite3

conn = sqlite3.connect("fitness.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS workouts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    pushups INTEGER,
    squats INTEGER
)
""")

conn.commit()
conn.close()

print("Workout Table Created")