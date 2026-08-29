import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="apollo"  # Replace with your database name
)
cursor = conn.cursor()
print("Connected to the database!")

def create():
    sql =" create table employees2(name varchar(10),age int,department varchar(10))"
    cursor.execute(sql)

def insert():
    sql = "INSERT INTO employees2(name, age, department) VALUES (%s, %s, %s)"
    values = ("Alice", 30, "HR")
    cursor.execute(sql, values)

    # Commit the transaction
    conn.commit()
    print(cursor.rowcount, "record inserted.")

    sql = "INSERT INTO employees2(name, age, department) VALUES (%s, %s, %s)"
    values = ("Bob", 31, "IT")
    cursor.execute(sql, values)

    # Commit the transaction
    conn.commit()
    print(cursor.rowcount, "record inserted.")

def view():
    sql = "SELECT * FROM employees2"
    cursor.execute(sql)

    # Fetch all rows
    result = cursor.fetchall()
    for row in result:
        print(row)
def update():
    sql = "UPDATE employees2 SET age = %s WHERE name = %s"
    values = (32, "Alice")
    cursor.execute(sql, values)

    # Commit the transaction
    conn.commit()
    print(cursor.rowcount, "record updated.")

def delete():
    sql = "DELETE FROM employees2 WHERE name = %s"
    values = ("Alice",)
    cursor.execute(sql, values)

    # Commit the transaction
    conn.commit()
    print(cursor.rowcount, "record deleted.")

while True:
    print("1.Create\n2.Insert\n3.View\n4.Update\n5.Delete\n6.Exit")
    ch=int(input('Enter choice'))
    if ch==1:
        create()
    
