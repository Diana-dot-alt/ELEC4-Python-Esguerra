
# Name: Diana C. Esguerra
# Section: IV - BSIT - B
# Activity: P5 - Student Information File System
# Date: December 4, 2026

FILE_NAME = "set2/p5/students.txt"


# Load existing student records
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")
                if len(data) == 4:
                    students.append(data)

    except FileNotFoundError:
        pass

    return students


# Save student records
def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write("|".join(student) + "\n")


# Add a student
def add_student(students):
    student_id = input("Enter Student ID: ")

    if any(student[0] == student_id for student in students):
        print("Student ID already exists.")
        return

    name = input("Enter Full Name: ")
    section = input("Enter Course/Section: ")

    try:
        average = float(input("Enter General Average: "))

        if not 0 <= average <= 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid average. Please enter a number.")
        return

    students.append([student_id, name, section, str(average)])
    save_students(students)
    print("Student added successfully!")


# Display all students
def display_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Course/Section: {student[2]}")
        print(f"General Average: {student[3]}")
        print("------------------------")


# Search student by ID
def search_student(students):
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student[0] == student_id:
            print("\nStudent Found!")
            print(f"ID: {student[0]}")
            print(f"Name: {student[1]}")
            print(f"Course/Section: {student[2]}")
            print(f"General Average: {student[3]}")
            return

    print("Student not found.")


# Update student information
def update_student(students):
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student[0] == student_id:
            print("Enter the new information.")

            student[1] = input("New Full Name: ")
            student[2] = input("New Course/Section: ")

            try:
                average = float(input("New General Average: "))

                if not 0 <= average <= 100:
                    print("Average must be between 0 and 100.")
                    return

            except ValueError:
                print("Invalid average. Please enter a number.")
                return

            student[3] = str(average)
            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found.")


# Main program
students = load_students()

while True:
    print("\n===== STUDENT INFORMATION SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student Information")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        display_students(students)
    elif choice == "3":
        search_student(students)
    elif choice == "4":
        update_student(students)
    elif choice == "5":
        print("Program closed. Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")