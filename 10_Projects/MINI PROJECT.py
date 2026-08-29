import random
import datetime
import mysql.connector


# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="miniproject"
)

cursor = conn.cursor()


# Create members table if it does not exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS members (
        Name VARCHAR(25),
        ID_no INT PRIMARY KEY,
        Password VARCHAR(5),
        Entered_dateTime DATETIME
    )
""")


print("\nWELCOME TO YOUR PROFILE\n")
print("Select, who are you:")
print("* 1 for NEW MEMBER")
print("* 2 for EXISTING MEMBER")

who_r_u = int(input("Your choice: "))


# Characters used to generate password
hidden_code = "abcdefghijklmnopqrstuvwxyz123456789!@#$%^&*()"


# NEW MEMBER
if who_r_u == 1:

    name = input("Enter Your Name: ")

    ID_no = random.randint(10000, 99999)

    password = "".join(
        random.choices(hidden_code, k=5)
    )

    entered_datetime = datetime.datetime.now()

    try:

        cursor.execute(
            """
            INSERT INTO members
            (Name, ID_no, Password, Entered_dateTime)
            VALUES (%s, %s, %s, %s)
            """,
            (name, ID_no, password, entered_datetime)
        )

        conn.commit()

        print("\nMember successfully registered!")
        print(f"Hi {name}!")
        print(f"Your ID is: {ID_no}")
        print(f"Your secret password is: {password}")
        print(f"Registered on: {entered_datetime}")

    except mysql.connector.Error as err:

        print("Database Error:", err)


# EXISTING MEMBER
elif who_r_u == 2:

    ID_no = int(input("Enter Your ID: "))
    password = input("Enter Your Password: ")

    cursor.execute(
        """
        SELECT Name, Entered_dateTime
        FROM members
        WHERE ID_no = %s AND Password = %s
        """,
        (ID_no, password)
    )

    details = cursor.fetchone()

    if details:

        name, entered_datetime = details

        print("\nLogin Successful!")
        print(f"Hello {name}, Welcome Back!")
        print(f"You were added on {entered_datetime}")

    else:

        print("\nYour ID or Password is wrong!")
        print("Please try again.")


# INVALID OPTION
else:

    print("\nOut of the selected options.")


# Close database connection
cursor.close()
conn.close()
