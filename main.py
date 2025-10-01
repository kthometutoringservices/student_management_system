from student import add_student, get_students, update_student, delete_student

# Students add करना
add_student("Suman", 21, "A")
add_student("Rohit", 22, "B")

# Students दिखाना
print("Before update & delete:")
for i, s in enumerate(get_students()):
    print(f"{i}: {s.name}, {s.age}, {s.grade}")

# Update & delete करना
update_student(0, grade="A+")
delete_student(1)

# Students दिखाना
print("\nAfter update & delete:")
for i, s in enumerate(get_students()):
    print(f"{i}: {s.name}, {s.age}, {s.grade}")
