import logging

def add_student_to_university(universities, u_id, student_id, student_name, age, branch):
    try:
        if u_id in universities:
            if student_id in universities[u_id]:
                print("Student already exists.")
                logging.warning(f"Student with ID {student_id} already exists.")
                
            else:
                universities[u_id][student_id] = [student_name, age, branch]
                print("Student added successfully.")
                logging.info(f"Student {student_name} added to University {u_id}.")
        else:
            print("University not found.")
            logging.warning(f"University with ID {u_id} not found.")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))


# import logging

# def add_student_to_university(universities, u_id, student_id, student_name, age, branch):
#     try:
#         # Check if Student ID already exists in any university
#         for uni_id, students in universities.items():
#             if student_id in students:
#                 print(f"Student ID {student_id} already exists in University {uni_id}.")
#                 logging.warning(f"Duplicate Student ID {student_id} attempted in University {u_id}.")
#                 return

#         # Check if the university exists
#         if u_id not in universities:
#             print("University not found.")
#             logging.warning(f"University with ID {u_id} not found.")
#             return

#         # Add the student
#         universities[u_id][student_id] = [student_name, age, branch]

#         print("Student added successfully.")
#         logging.info(f"Student '{student_name}' (ID: {student_id}) added to University {u_id}.")

#     except Exception as e:
#         print("Error:", e)
#         logging.error(str(e))