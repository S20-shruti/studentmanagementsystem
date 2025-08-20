# import sqlite3

# # Database connection
# con = sqlite3.connect("students.db")
# cur = con.cursor()

# # Table create if not exists
# cur.execute('''CREATE TABLE IF NOT EXISTS students
#                (roll_no INTEGER PRIMARY KEY, name TEXT, age INTEGER, course TEXT)''')

# # Function to add student
# def add_student():
#     roll = int(input("Enter Roll Number: "))
#     name = input("Enter Name: ")
#     age = int(input("Enter Age: "))
#     course = input("Enter Course: ")
#     try:
#         cur.execute("INSERT INTO students VALUES (?, ?, ?, ?)", (roll, name, age, course))
#         con.commit()
#         print("Student added successfully!")
#     except sqlite3.IntegrityError:
#         print("Roll number already exists!")

# # Function to view all students
# def view_students():
#     cur.execute("SELECT * FROM students")
#     rows = cur.fetchall()
#     if rows:
#         print("\nAll Students:")
#         for row in rows:
#             print(f"Roll No: {row[0]}, Name: {row[1]}, Age: {row[2]}, Course: {row[3]}")
#     else:
#         print("No students found!")

# # Function to update student
# def update_student():
#     roll = int(input("Enter Roll Number to update: "))
#     cur.execute("SELECT * FROM students WHERE roll_no=?", (roll,))
#     if cur.fetchone():
#         name = input("Enter new Name: ")
#         age = int(input("Enter new Age: "))
#         course = input("Enter new Course: ")
#         cur.execute("UPDATE students SET name=?, age=?, course=? WHERE roll_no=?", (name, age, course, roll))
#         con.commit()
#         print("Student updated successfully!")
#     else:
#         print("Student not found!")

# # Function to delete student
# def delete_student():
#     roll = int(input("Enter Roll Number to delete: "))
#     cur.execute("SELECT * FROM students WHERE roll_no=?", (roll,))
#     if cur.fetchone():
#         cur.execute("DELETE FROM students WHERE roll_no=?", (roll,))
#         con.commit()
#         print("Student deleted successfully!")
#     else:
#         print("Student not found!")

# # Menu
# def menu():
#     while True:
#         print("\n----- Student Management System -----")
#         print("1. Add Student")
#         print("2. View All Students")
#         print("3. Update Student")
#         print("4. Delete Student")
#         print("5. Exit")
#         choice = input("Enter your choice: ")

#         if choice == '1':
#             add_student()
#         elif choice == '2':
#             view_students()
#         elif choice == '3':
#             update_student()
#         elif choice == '4':
#             delete_student()
#         elif choice == '5':
#             print("Exiting program...")
#             break
#         else:
#             print("Invalid choice! Try again.")

# menu()
# con.close()