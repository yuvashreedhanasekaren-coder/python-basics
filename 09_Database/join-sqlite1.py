import sqlite3

# Connect to database (creates file if it doesn't exist)
conn = sqlite3.connect('Company.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''
    CREATE TABLE IF NOT EXISTS employee (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        department TEXT,
        salary INTEGER,
        experience INTEGER,
        trainer INTEGER)'''
               )

conn.commit()

def add_employee(name, age, department, salary, experience, trainer):
    cursor.execute("INSERT INTO employee (name, age, department, salary, experience, trainer) VALUES (?, ?, ?, ?, ?, ?)", (name, age, department, salary, experience, trainer))
    conn.commit()
    print(" Employees details added successfully!")

def view_employee():
    cursor.execute("SELECT * FROM employee")
    rows = cursor.fetchall()
    print("\n All Employee:")
    for row in rows:
        print(row)

def search_employee_by_name(name):
    cursor.execute("SELECT * FROM employee WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()
    print("\n Search Results:")
    for row in rows:
        print(row)

def delete_employee(employee_id):
    cursor.execute("DELETE FROM employee WHERE id = ?", (employee_id,))
    conn.commit()
    print(" Employee deleted.")

def menu():
    while True:
        print("\n EMPLOYEE DATABASE")
        print("1. Add Employee")
        print("2. View Employee")
        print("3. Search Employee by Name")
        print("4. Delete Employee by ID")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            Name = input("Enter name: ")
            Age = int(input("Enter age: "))
            Department = input("Enter department: ")
            Salary = int(input("Enter your salary: "))
            Experience = int(input("Enter your experience: "))
            Trainer = int(input("Enter how many trainee you have:"))
            
            add_employee(Name, Age, Department, Salary, Experience, Trainer)

        elif choice == '2':
            view_employee()

        elif choice == '3':
            name = input("Enter name to search: ")
            search_employee_by_name(name)

        elif choice == '4':
            employee_id = int(input("Enter Employee ID to delete: "))
            delete_employee(employee_id)

        elif choice == '5':
            print(" Goodbye!")
            break

        else:
            print(" Invalid choice. Try again.")

menu()
