
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

pushups = [20, 25, 30, 35, 40, 45, 50]

plt.plot(days, pushups, marker="o")

plt.title("Weekly Pushup Progress")
plt.xlabel("Days")
plt.ylabel("Pushups")

plt.grid(True)

plt.show()