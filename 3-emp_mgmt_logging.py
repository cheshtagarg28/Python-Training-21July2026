import logging

logging.basicConfig(
    filename="employee.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

employee = [
    {"id": 1, "name": "A", "designation": "Developer"},
    {"id": 2, "name": "B", "designation": "Tester"},
    {"id": 3, "name": "C", "designation": "Manager"}
]

def add_employee(employee):
    index = int(input("Enter index: "))
    emp_id = int(input("Enter Employee ID: "))
    emp_name = input("Enter Employee Name: ")
    designation = input("Enter Employee Designation: ")

    # Check if Employee ID already exists
    for emp in employee:
        if emp["id"] == emp_id:
            print("Employee ID already exists.")
            logging.warning(f"Duplicate Employee ID entered: {emp_id}")
            return

    new_employee = {
        "id": emp_id,
        "name": emp_name,
        "designation": designation
    }

    if index < 0 or index > len(employee):
        print("Invalid Index")
        logging.warning("Invalid index entered while adding employee.")
    else:
        employee.insert(index, new_employee)
        print("Employee added successfully.")
        logging.info(f"Employee added: ID={emp_id}, Name={emp_name}, Designation={designation}")

def display_employee(employee):
    if len(employee) == 0:
        print("No employee found")
        logging.info("Display attempted. Employee list is empty.")
    else:
        print("\nEmployee Details:")
        logging.info("Displayed employee list.")
        for i, emp in enumerate(employee):
            print(f"{i}. ID: {emp['id']}")
            print(f"   Name: {emp['name']}")
            print(f"   Designation: {emp['designation']}")
            print("-----------------------")

def search_employee(employee):
    emp_name = input("Enter employee name to search: ")
    found = False

    for i, emp in enumerate(employee):
        if emp["name"].lower() == emp_name.lower():
            print("Employee Found")
            print(f"Index: {i}")
            print(f"ID: {emp['id']}")
            print(f"Name: {emp['name']}")
            print(f"Designation: {emp['designation']}")
            logging.info(f"Employee found: {emp_name}")
            found = True
            break

    if not found:
        print("Employee not found")
        logging.warning(f"Employee not found: {emp_name}")

while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_employee(employee)

        elif choice == 2:
            display_employee(employee)

        elif choice == 3:
            search_employee(employee)

        elif choice == 4:
            print("Exiting program...")
            logging.info("Program exited.")
            break

        else:
            print("Invalid choice!")
            logging.warning("Invalid menu choice entered.")

    except ValueError:
        print("Please enter a valid number.")
        logging.error("ValueError: Non-numeric input entered.")

logging.shutdown()

with open("employee.log", "r") as file:
    print("\n===== Log File =====")
    print(file.read())