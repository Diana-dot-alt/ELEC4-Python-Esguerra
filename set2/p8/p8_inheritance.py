# Name: Diana C. Esguerra
# Section: IV - BSIT - B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 4, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi! My name is {self.name} and I am {self.age} years old.")


# Child class: Student
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override introduce method
    def introduce(self):
        print("\n===== STUDENT INFORMATION =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Student ID: {self.student_id}")
        print(f"Course: {self.course}")
        print(f"Hello! I am {self.name}, a student taking {self.course}.")


# Child class: Teacher
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    # Override introduce method
    def introduce(self):
        print("\n===== TEACHER INFORMATION =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Subject: {self.subject}")
        print(f"Hello! I am {self.name}, and I teach {self.subject}.")


# Create objects
person1 = Person("Dea", 21)

student1 = Student("Diana C. Esguerra", 21, "23-LN-5099", "BSIT")
student2 = Student("Jhon Kurt V. Agaton", 21, "23-LN-5100", "BSIT")

teacher1 = Teacher("Mr. Carl", 25, "T-102", "LN01_ELEC4 Elective 4 (Special Topics on Web and Mobile 2)")

# Store different objects in one list
people = [person1, student1, student2, teacher1]

# Display introductions
print("===== INHERITANCE AND POLYMORPHISM =====")

for person in people:
    person.introduce()


# Explanation:
# Inheritance allows Student and Teacher to reuse the attributes
# and methods of the parent Person class.
# The super() function calls the constructor of the parent class.
# Polymorphism allows different classes to use the same introduce()
# method but display different outputs depending on the object.