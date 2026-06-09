import customtkinter as ctk
from tkinter import messagebox
import mysql.connector
import bcrypt

from dashboard import open_dashboard
from admin_panel import open_admin

# -------------------
# Theme Settings
# -------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# -------------------
# Database Connection
# -------------------
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

cursor = conn.cursor()

# -------------------
# Main Window
# -------------------
root = ctk.CTk()
root.title("MentorLink")
root.geometry("500x700")

# -------------------
# Title
# -------------------
title = ctk.CTkLabel(
    root,
    text="MentorLink",
    font=("Arial", 32, "bold")
)
title.pack(pady=(20,5))

subtitle = ctk.CTkLabel(
    root,
    text="Student Guidance Platform",
    font=("Arial", 16)
)
subtitle.pack(pady=(0,20))

# -------------------
# Main Frame
# -------------------
frame = ctk.CTkFrame(
    root,
    width=420,
    corner_radius=20
)
frame.pack(pady=10, padx=20)

# -------------------
# Input Fields
# -------------------
name_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Full Name",
    width=320,
    height=40
)
name_entry.pack(pady=10)

email_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Email",
    width=320,
    height=40
)
email_entry.pack(pady=10)

password_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Password",
    show="*",
    width=320,
    height=40
)
password_entry.pack(pady=10)

branch_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Branch",
    width=320,
    height=40
)
branch_entry.pack(pady=10)

skills_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Skills",
    width=320,
    height=40
)
skills_entry.pack(pady=10)

interests_entry = ctk.CTkEntry(
    frame,
    placeholder_text="Interests",
    width=320,
    height=40
)
interests_entry.pack(pady=10)

# -------------------
# Signup Function
# -------------------
def signup():

    name = name_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    branch = branch_entry.get()
    skills = skills_entry.get()
    interests = interests_entry.get()

    cursor.execute(
        "SELECT * FROM students WHERE email=%s",
        (email,)
    )

    if cursor.fetchone():
        messagebox.showerror(
            "Error",
            "Email already exists!"
        )
        return

    hashed_password = bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    )

    query = """
    INSERT INTO students
    (name,email,password,branch,skills,interests)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(
        query,
        (
            name,
            email,
            hashed_password,
            branch,
            skills,
            interests
        )
    )

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Signup Successful!"
    )

# -------------------
# Student Login
# -------------------
def login():

    email = email_entry.get()
    password = password_entry.get()

    cursor.execute(
        "SELECT * FROM students WHERE email=%s",
        (email,)
    )

    user = cursor.fetchone()

    if user:

        stored_password = user[3]

        if bcrypt.checkpw(
            password.encode('utf-8'),
            stored_password
            if isinstance(stored_password, bytes)
            else stored_password.encode('utf-8')
        ):

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )

            root.destroy()

            open_dashboard(
                user[1],
                user[0]
            )

        else:
            messagebox.showerror(
                "Error",
                "Wrong Password"
            )

    else:
        messagebox.showerror(
            "Error",
            "User Not Found"
        )

# -------------------
# Admin Login
# -------------------
def admin_login():

    email = email_entry.get()
    password = password_entry.get()

    if (
        email == "admin@mentorlink.com"
        and
        password == "admin123"
    ):

        messagebox.showinfo(
            "Success",
            "Admin Login Successful"
        )

        open_admin()

    else:

        messagebox.showerror(
            "Error",
            "Invalid Admin Credentials"
        )

# -------------------
# Buttons
# -------------------
ctk.CTkButton(
    frame,
    text="Signup",
    width=320,
    height=45,
    corner_radius=15,
    command=signup
).pack(pady=10)

ctk.CTkButton(
    frame,
    text="Student Login",
    width=320,
    height=45,
    corner_radius=15,
    command=login
).pack(pady=10)

ctk.CTkButton(
    frame,
    text="Admin Login",
    width=320,
    height=45,
    corner_radius=15,
    fg_color="#8B0000",
    hover_color="#660000",
    command=admin_login
).pack(pady=15)

root.mainloop()