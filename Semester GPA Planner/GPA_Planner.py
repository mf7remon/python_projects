courses = []

grade_points = {
    "A+": 4.00,
    "A": 3.75,
    "A-": 3.50,
    "B+": 3.25,
    "B": 3.00,
    "B-": 2.75,
    "C+": 2.50,
    "C": 2.25,
    "D": 2.00,
    "F": 0.00
}


def add_course():
    course_name = input("Course Name: ")

    try:
        credit = float(input("Credit: "))
    except ValueError:
        print("Invalid Credit!")
        return

    grade = input("Grade (A+, A, A-, B+, B, B-, C+, C, D, F): ").upper()

    if grade not in grade_points:
        print("Invalid Grade!")
        return

    course = {
        "name": course_name,
        "credit": credit,
        "grade": grade
    }

    courses.append(course)

    print("Course Added Successfully!")


def view_courses():
    if len(courses) == 0:
        print("No Courses Added!")
        return

    print("\n===== COURSE LIST =====")

    for course in courses:
        print(f"Course : {course['name']}")
        print(f"Credit : {course['credit']}")
        print(f"Grade  : {course['grade']}")
        print("------------------------")


def calculate_gpa():
    if len(courses) == 0:
        print("No Courses Found!")
        return

    total_points = 0
    total_credits = 0

    for course in courses:
        gp = grade_points[course["grade"]]

        total_points += gp * course["credit"]
        total_credits += course["credit"]

    gpa = total_points / total_credits

    print(f"\nSemester GPA = {gpa:.2f}")


def total_credits():
    credits = 0

    for course in courses:
        credits += course["credit"]

    print(f"\nTotal Credits = {credits}")


def highest_grade():
    if len(courses) == 0:
        print("No Courses Found!")
        return

    best_course = courses[0]
    best_point = grade_points[best_course["grade"]]

    for course in courses:
        current_point = grade_points[course["grade"]]

        if current_point > best_point:
            best_point = current_point
            best_course = course

    print("\nBest Course:")
    print(f"Course Name : {best_course['name']}")
    print(f"Grade       : {best_course['grade']}")


def clear_courses():
    courses.clear()
    print("All Courses Removed!")


while True:

    print("\n===== SEMESTER GPA PLANNER =====")
    print("1. Add Course")
    print("2. View Courses")
    print("3. Calculate GPA")
    print("4. Total Credits")
    print("5. Best Course")
    print("6. Clear All Courses")
    print("7. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_course()

    elif choice == "2":
        view_courses()

    elif choice == "3":
        calculate_gpa()

    elif choice == "4":
        total_credits()

    elif choice == "5":
        highest_grade()

    elif choice == "6":
        clear_courses()

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")