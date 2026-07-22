import logging

def view_all_universities(universities):
    try:
        if not universities:
            print("No universities found.")
            logging.warning("No universities found.")
        else:
            print("\n===== University Details =====")
            for u_id, students in universities.items():
                print(f"\nUniversity ID: {u_id}")
                for sid, data in students.items():
                    print(f"Student ID : {sid}")
                    print(f"Name       : {data[0]}")
                    print(f"Age        : {data[1]}")
                    print(f"Branch     : {data[2]}")
                    print("----------------------")

                logging.info(f"Displayed University ID: {u_id}")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))