import sqlite3

# Connect to database (creates file if it doesn't exist)
conn = sqlite3.connect('Students.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        grade TEXT
    )
''')

conn.commit()

def add_student(name, age, grade):
    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
    conn.commit()
    print(" Student added successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    print("\n All Students:")
    for row in rows:
        print(row)

def search_student_by_name(name):
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()
    print("\n Search Results:")
    for row in rows:
        print(row)

def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    print(" Student deleted (if ID was found).")

def menu():
    while True:
        print("\n Student Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student by Name")
        print("4. Delete Student by ID")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            grade = input("Enter grade: ")
            add_student(name, age, grade)

        elif choice == '2':
            view_students()

        elif choice == '3':
            name = input("Enter name to search: ")
            search_student_by_name(name)

        elif choice == '4':
            student_id = int(input("Enter student ID to delete: "))
            delete_student(student_id)

        elif choice == '5':
            print(" Goodbye!")
            break

        else:
            print(" Invalid choice. Try again.")

menu()
