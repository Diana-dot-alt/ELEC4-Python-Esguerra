# Name: Diana C. Esguerra
# Section: IV - BSIT - B
# Activity: P7 - Student Management System with Classes
# Date: December 4, 2026


# Student class
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    # Getter for private grade
    def get_grade(self):
        return self.__grade

    # Setter with grade validation
    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
        else:
            print("Invalid grade. Grade must be between 0 and 100.")

    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Grade: {self.get_grade()}")
        print("------------------------")


# Subject class
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.subject_code} - {self.subject_name}")


# Section class
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []
        self.subjects = []

    def add_student(self, student):
        self.students.append(student)

    def add_subject(self, subject):
        self.subjects.append(subject)

    def display_section(self):
        print(f"\n===== SECTION: {self.section_name} =====")

        print("\nEnrolled Subjects:")
        for subject in self.subjects:
            subject.display_subject()

        print("\nStudent Records:")
        for student in self.students:
            student.display_info()


# Main program
section = Section("IV-BSIT-B")

# Create three student objects
student1 = Student("23-LN-5099", "Diana C. Esguerra", 80)
student2 = Student("23-LN-5100", "Jhon Kurt V. Agaton", 85)
student3 = Student("23-LN-5101", "Estifanie Fernando", 90)

# Add students to the section
section.add_student(student1)
section.add_student(student2)
section.add_student(student3)

# Create subject objects
subject1 = Subject("LN01_ELEC4", "Elective 4 (Special Topics on Web and Mobile 2)")
subject2 = Subject("CC103", "Object-Oriented Programming")

# Add subjects to the section
section.add_subject(subject1)
section.add_subject(subject2)

# Display original student records
print("===== ORIGINAL STUDENT RECORDS =====")
section.display_section()

# Update one student's grade
print("\n===== UPDATING STUDENT GRADE =====")
student1.set_grade(96)
print("Diana's grade has been updated successfully!")

# Display updated records
print("\n===== UPDATED STUDENT RECORDS =====")
section.display_section()
