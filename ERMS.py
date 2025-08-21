def add_data():
    with open("detail.txt", "a") as f:
        Id = int(input("Enter your id"))
        Name = input("Enter your name:")
        Age = int(input("Enter your age:"))
        dep = input("Enter department:")
        salary = int(input("Enter salary:"))

        f.write(f"{Id},{Name},{Age},{dep},{salary}\n")


def view_data():
    with open("detail.txt", "r") as f:
        for line in f:
            print(line)


def search():
    employee = input("enter youtr id")
    with open("detail.txt", "r") as f:
        for line in f:
            eid, name, age, dept, salary = line.strip().split(",")
            if employee == eid:
                print(
                    f"ID:{eid},Name:{name},Age:{age},Department:{dept},Salary:{salary}"
                )


def update():
    user_input = input("eneter the input:")
    with open("detail.txt", "r") as f:
        lines = f.readlines()
    with open("detail.txt", "w") as f:
        for line in lines:
            eid, name, age, dep, salary = line.strip().split(",")
            if user_input == eid:
                new_name = input(f"update your name {name} :") or name
                new_age = input(f"update your age {age} :") or age
                new_dep = input(f"update your dep {dep} :") or dep
                new_salary = input(f"update your salary {salary} :") or salary
                f.write(f"{eid},{new_name},{new_age},{new_dep},{new_salary}")
                print("Datas update successful👍")

            else:
                f.write(line)


def delete():
    user_input = input("enter the id")
    with open("detail.txt", "r") as f:
        line = f.readlines()

    with open("detail.txt", "w") as f:
        for i in line:
            eid, name, age, dep, salary = i.strip().split(",")

            if user_input == eid:
                print(f"delete record{eid},{name},{age},{dep},{salary}")
                print("Deleted succesfully✅")

            else:
                f.write(i)


while True:
    print("===Employee Management system===")
    print(
        "1.Add employee\n2.Display employee\n3.Search employee\n4.update employee\n5.delete employee\n6.Exit"
    )
    user_input = int(input("enter the choice:"))
    if user_input == 1:
        add_data()
    elif user_input == 2:
        view_data()
    elif user_input == 3:
        search()
    elif user_input == 4:
        update()
    elif user_input == 5:
        delete()
    elif user_input == 6:
        print("Good Bye😊")
    else:
        print("Invalid Choice🤦")
        break

