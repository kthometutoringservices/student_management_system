# student.py
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

students = []

def add_student(name, age, grade):
    student = Student(name, age, grade)
    students.append(student)
    return student

def get_students():
    return students

def update_student(index, name=None, age=None, grade=None):
    if 0 <= index < len(students):
        if name: students[index].name = name
        if age: students[index].age = age
        if grade: students[index].grade = grade
        return students[index]
    return None

def delete_student(index):
    if 0 <= index < len(students):
        return students.pop(index)
    return None
print("Hello Student Management System")
