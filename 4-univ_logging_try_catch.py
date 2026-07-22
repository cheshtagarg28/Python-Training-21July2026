import logging
import student_univ_modules
import view_student
import add_student

logging.basicConfig(
    filename="university.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

universities = {}

while True:
    print("\n========== Student Management System ==========")
    print("1. Add University")
    print("2. View All Universities")
    print("3. Add Student to University")
    print("4. Exit")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            try:
                u_id = int(input("Enter University ID: "))
                student_id = int(input("Enter Student ID: "))
                student_name = input("Enter Student Name: ")
                age = int(input("Enter Student Age: "))
                branch = input("Enter Student Branch: ")

                student_list = {
                    student_id: [student_name, age, branch]
                }

                student_univ_modules.add_university(
                    universities,
                    u_id,
                    student_list
                )

            except ValueError:
                print("Please enter valid numeric values.")
                logging.error("Invalid input while adding university.")

            except Exception as e:
                print("Error:", e)
                logging.error(str(e))

        elif choice == 2:
            view_student.view_all_universities(universities)

        elif choice == 3:
            try:
                u_id = int(input("Enter University ID: "))
                student_id = int(input("Enter Student ID: "))
                student_name = input("Enter Student Name: ")
                age = int(input("Enter Student Age: "))
                branch = input("Enter Student Branch: ")

                add_student.add_student_to_university(
                    universities,
                    u_id,
                    student_id,
                    student_name,
                    age,
                    branch
                )

            except ValueError:
                print("Please enter valid numeric values.")
                logging.error("Invalid input while adding student.")

            except Exception as e:
                print("Error:", e)
                logging.error(str(e))

        elif choice == 4:
            print("Exiting...")
            logging.info("Program exited successfully.")
            break

        else:
            print("Invalid choice.")
            logging.warning("Invalid menu choice.")

    except ValueError:
        print("Please enter a valid menu choice.")
        logging.error("ValueError: Invalid menu choice.")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))

logging.shutdown()

try:
    with open("university.log", "r") as file:
        print("\n========== Log File ==========")
        print(file.read())

except FileNotFoundError:
    print("Log file not found.")

except Exception as e:
    print("Error reading log file:", e)