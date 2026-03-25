
employees = {}

while True:
    print("\n1. Add Employee\n2. Remove Employee\n3. Display Employees\n4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter employee name: ")
        employees[name] = "Present"
    elif choice == "2":
        name = input("Enter employee name: ")
        employees.pop(name, None)
    elif choice == "3":
        print("Employees:", employees)
    elif choice == "4":
        break




