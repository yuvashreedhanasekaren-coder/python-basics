import sqlite3
conn = sqlite3.connect('example.db')
cursor = conn.cursor()

def create():
    cursor.exectue('''create TABLE IF NOT EXISTS users3(
                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                      name varchar(10),
                      age INTEGER)
                   ''')
    print("Table created")

def insert():
    cursor.execute("INSERT INTO user3(name,age) VALUES ('yuva',20)")
    cursor.execute("INSERT INTO user3(name,age) VALUES ('shree',25)")
    cursor.exectue("INSERT INTO user3(name,age) VALUES ('Charlie',30)")

def view():
    print("User after insertion:")
    cursor.execute("SELECT * FROM users3")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

#usage---
while True:
    print("\n MENU \n *For CREATE press 1 \n *For INSERT press 2\n *For VIEW press 3\n *For UPDATE press 4\n *For EXIT press 5")
    ch = int(input("Enter ch:"))
    if ch == 1:
        insert()
    elif ch == 2:
        view()
    elif ch== 5:
        break
    else:
        print("Invalid choice! Try again")

conn.close()
    

    

        
