import uuid
import json


class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.user_id = uuid.uuid4()

    def user_info(self):
        print(f"User ID: {self.user_id} ")
        print(f"User Name: {self.name}")
        print(f"User Age: {self.age} ")


users = []

while True:
    menu = ("Add info", "view info", "Exit")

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
            print("No users in db")
        else:
            for user in users:
                user.user_info()
    elif choice == 3:
        print("Good bye")
        break
    else:
        print("Invalid choice")

data = []

for user in users:
    data.append({"id": str(user.user_id), "name": user.name, "age": user.age})

with open("user json", "w") as file:
    json.dump(data, file)
