print("NEW VERSION LOADED")

while True:
    user = input("You: ").lower()

    if user == "hi":
        print("Hello Athlete!")
    elif user == "motivation":
        print("Never give up!")
    elif user == "exit":
        break
    else:
        print("Unknown command")