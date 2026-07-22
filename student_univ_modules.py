import logging

def add_university(universities, u_id, student_list):
    try:
        if u_id in universities:
            print(f"University with ID {u_id} already exists.")
            logging.warning(f"University with ID {u_id} already exists.")
        else:
            universities[u_id] = student_list
            print("University added successfully.")
            logging.info(f"University with ID {u_id} added successfully.")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))