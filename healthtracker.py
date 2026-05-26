import uuid
import json
import csv


class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.user_id = uuid.uuid4()
        self.vitals = []

    def add_vitals(self, water, steps, calories, sleep):
        self.vitals.append(
            {"water": water, "steps": steps, "calories": calories, "sleep": sleep}
        )

    def user_info(self):
        return f"User ID: {self.user_id} User Name: {self.name} User Age: {self.age}"
        # print(f"User ID: {self.user_id} ")
        # print(f"User Name: {self.name}")
        # print(f"User Age: {self.age} ")


users = []

while True:
    menu = ("Add info", "View info", "Add vitals", "View vitals", "Exit")

    for i, item in enumerate(menu, start=1):
        print(f"{i}. {item}")

    try:
        choice = int(input("enter your choice: "))
    except ValueError:
        print("Enter a number")
        continue

    if choice == 1:
        name = input("Enter your name:")
        while True:
            try:
                age = int(input("Enter your age:"))
                break
            except ValueError:
                print("Enter a number")

        users.append(User(name, age))
        print("user successfully added")
    elif choice == 2:
        if not users:
            print("No users available")
        else:
            for user in users:
                print(user.user_info())
    elif choice == 3:
        if not users:
            print("No users user available")
            continue

        for index, user in enumerate(users):
            print(f"{index}. {user.name}")

        try:
            selected = int(input("Select user index to add vitals: "))
            if selected < 0 or selected >= len(users):
                print("Invalid user index")
                continue
            water = float(input("How many litres of water did you take today? "))
            steps = float(input("how many steps did you walk today? "))
            calories = float(input("how many calories did you take today? "))
            sleep = float(input("how many hours did you sleep today? "))
        except ValueError:
            print("enter a number")
            continue

        users[selected].add_vitals(water, steps, calories, sleep)
        print("Vitals added successfully")

    elif choice == 4:
        if not users:
            print("No vitals available")
        else:
            for index, user in enumerate(users, start=1):
                print(f"{index}. {user.name}")
            try:
                selected = int(input("Select user index to view vitals: "))
                if selected < 0 or selected >= len(users):
                    print("Invalid user index")
                    continue
            except ValueError:
                print("Enter a number")
                continue

            user = users[selected]
            if not user.vitals:
                print("No vitals recorded for this user")
            else:
                print(f"Vitals for {user.name}:")
                for entry in user.vitals:
                    print(entry)

    elif choice == 5:
        print("Good bye")
        break
    else:
        print("Invalid choice")


data = []

for user in users:
    data.append(
        {
            "id": str(user.user_id),
            "name": user.name,
            "age": user.age,
            "Vitals": user.vitals,
        }
    )


with open("user.json", "w") as file:
    json.dump(data, file, indent=4)
with open("user_records.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Header row
    writer.writerow(["user_id", "name", "age", "water", "steps", "calories", "sleep"])

    # Data rows
    for user in users:
        for vital in user.vitals:
            writer.writerow(
                [
                    str(user.user_id),
                    user.name,
                    user.age,
                    vital["water"],
                    vital["steps"],
                    vital["calories"],
                    vital["sleep"],
                ]
            )

print("CSV file created successfully")
