import mysql.connector
import bcrypt

# Database connection
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

cursor = conn.cursor()


# Signup
def signup():

    name = input("Enter Name: ")
    email = input("Enter Email: ")
    password = input("Enter Password: ")
    branch = input("Enter Branch: ")
    skills = input("Enter Skills: ")
    interests = input("Enter Interests: ")

    # Check duplicate email
    cursor.execute(
        "SELECT * FROM students WHERE email=%s",
        (email,)
    )

    if cursor.fetchone():
        print("Email already exists!")
        return

    # Hash password
    hashed_password = bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    )

    query = """
    INSERT INTO students
    (name,email,password,branch,skills,interests)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        name,
        email,
        hashed_password,
        branch,
        skills,
        interests
    )

    cursor.execute(query, values)
    conn.commit()

    print("Signup Successful!")


# Login
def login():

    email = input("Enter Email: ")
    password = input("Enter Password: ")

    cursor.execute(
        "SELECT * FROM students WHERE email=%s",
        (email,)
    )

    user = cursor.fetchone()

    if user:

        stored_password = user[3]

        if bcrypt.checkpw(
            password.encode('utf-8'),
            stored_password.encode('utf-8')
            if isinstance(stored_password, str)
            else stored_password
        ):
            print("Login Successful!")
            print("Welcome", user[1])
        else:
            print("Wrong Password")

    else:
        print("User not found")


# Menu
while True:

    print("\n--- MentorLink ---")
    print("1 Signup")
    print("2 Login")
    print("3 Exit")

    choice = input("Choice: ")

    if choice == "1":
        signup()

    elif choice == "2":
        login()

    elif choice == "3":
        break

    else:
        print("Invalid Choice")