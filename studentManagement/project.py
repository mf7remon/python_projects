"""                     Student Management System                   """



students = []


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")

    try:
        cgpa = float(input("Enter CGPA: "))
    except ValueError:
        print("Invalid CGPA!")
        return

    student = {
        "id": student_id,
        "name": name,
        "cgpa": cgpa
    }

    students.append(student)
    print("Student Added Successfully!")


def view_students():
    if len(students) == 0:
        print("No Student Found!")
        return

    print("\n----- Student List -----")

    for student in students:
        print(f"ID   : {student['id']}")
        print(f"Name : {student['name']}")
        print(f"CGPA : {student['cgpa']}")
        print("------------------------")


def search_student():
    search_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found!")
            print(f"ID   : {student['id']}")
            print(f"Name : {student['name']}")
            print(f"CGPA : {student['cgpa']}")
            return

    print("Student Not Found!")


def update_student():
    update_id = input("Enter Student ID to Update: ")

    for student in students:
        if student["id"] == update_id:

            new_name = input("Enter New Name: ")

            try:
                new_cgpa = float(input("Enter New CGPA: "))
            except ValueError:
                print("Invalid CGPA!")
                return

            student["name"] = new_name
            student["cgpa"] = new_cgpa

            print("Student Updated Successfully!")
            return

    print("Student Not Found!")


def delete_student():
    delete_id = input("Enter Student ID to Delete: ")

    for student in students:
        if student["id"] == delete_id:
            students.remove(student)
            print("Student Deleted Successfully!")
            return

    print("Student Not Found!")


while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")