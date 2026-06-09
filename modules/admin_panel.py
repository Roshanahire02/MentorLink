import customtkinter as ctk
from tkinter import messagebox
import mysql.connector

from mentor_answers import open_answers
from analytics import open_analytics
from leaderboard import open_leaderboard

# Theme
ctk.set_appearance_mode("dark")

# Database Connection
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = conn.cursor()


def open_admin():

    admin = ctk.CTkToplevel()
    admin.title("MentorLink Admin Panel")
    admin.geometry("1000x650")

    # Sidebar
    sidebar = ctk.CTkFrame(
        admin,
        width=220,
        corner_radius=0
    )
    sidebar.pack(
        side="left",
        fill="y"
    )

    # Title
    ctk.CTkLabel(
        sidebar,
        text="Admin Panel",
        font=("Arial", 24, "bold")
    ).pack(pady=30)

    # Content Area
    content = ctk.CTkFrame(admin)

    content.pack(
        side="right",
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    # Clear Content
    def clear_content():

        for widget in content.winfo_children():
            widget.destroy()

    # ==========================
    # Dashboard
    # ==========================

    def show_dashboard():

        clear_content()

        ctk.CTkLabel(
            content,
            text="Admin Dashboard",
            font=("Arial", 26, "bold")
        ).pack(pady=20)

        cursor.execute(
            "SELECT COUNT(*) FROM students"
        )
        students = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM questions"
        )
        questions = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM questions
            WHERE status='Approved'
        """)
        approved = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM questions
            WHERE status='Pending'
        """)
        pending = cursor.fetchone()[0]

        stats = [
            ("Total Students", students),
            ("Total Questions", questions),
            ("Approved Questions", approved),
            ("Pending Questions", pending)
        ]

        for title, value in stats:

            card = ctk.CTkFrame(
                content,
                height=90
            )

            card.pack(
                fill="x",
                padx=30,
                pady=10
            )

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 16, "bold")
            ).pack(pady=(10, 0))

            ctk.CTkLabel(
                card,
                text=str(value),
                font=("Arial", 28)
            ).pack()

    # ==========================
    # Students
    # ==========================

    def view_students():

        clear_content()

        ctk.CTkLabel(
            content,
            text="Students",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        cursor.execute("""
            SELECT
            student_id,
            name,
            email,
            branch
            FROM students
        """)

        rows = cursor.fetchall()

        textbox = ctk.CTkTextbox(
            content,
            width=700,
            height=450
        )

        textbox.pack(
            padx=10,
            pady=10
        )

        for row in rows:

            textbox.insert(
                "end",
                f"""
ID: {row[0]}
Name: {row[1]}
Email: {row[2]}
Branch: {row[3]}

------------------------------------
"""
            )

    # ==========================
    # Questions
    # ==========================

    def manage_questions():

        clear_content()

        ctk.CTkLabel(
            content,
            text="Manage Questions",
            font=("Arial", 22, "bold")
        ).pack(pady=10)

        cursor.execute("""
            SELECT
            question_id,
            question_text,
            status
            FROM questions
        """)

        rows = cursor.fetchall()

        for row in rows:

            frame = ctk.CTkFrame(content)

            frame.pack(
                fill="x",
                padx=10,
                pady=8
            )

            ctk.CTkLabel(
                frame,
                text=f"""
QID: {row[0]}

Question:
{row[1]}

Status: {row[2]}
""",
                justify="left"
            ).pack(
                side="left",
                padx=10
            )

            def approve(qid=row[0]):

                cursor.execute("""
                    UPDATE questions
                    SET status='Approved'
                    WHERE question_id=%s
                """,
                (qid,)
                )

                conn.commit()

                messagebox.showinfo(
                    "Success",
                    "Question Approved"
                )

                manage_questions()

            ctk.CTkButton(
                frame,
                text="Approve",
                width=100,
                command=approve
            ).pack(
                side="right",
                padx=10
            )

    # ==========================
    # Sidebar Buttons
    # ==========================

    btn_style = {
        "width": 180,
        "height": 45,
        "corner_radius": 12,
        "font": ("Arial", 14, "bold")
    }

    ctk.CTkButton(
        sidebar,
        text="Dashboard",
        command=show_dashboard,
        **btn_style
    ).pack(pady=8)

    ctk.CTkButton(
        sidebar,
        text="Students",
        command=view_students,
        **btn_style
    ).pack(pady=8)

    ctk.CTkButton(
        sidebar,
        text="Questions",
        command=manage_questions,
        **btn_style
    ).pack(pady=8)

    ctk.CTkButton(
        sidebar,
        text="Mentor Answers",
        command=open_answers,
        **btn_style
    ).pack(pady=8)

    ctk.CTkButton(
        sidebar,
        text="Analytics",
        command=open_analytics,
        **btn_style
    ).pack(pady=8)

    ctk.CTkButton(
        sidebar,
        text="Leaderboard",
        command=open_leaderboard,
        **btn_style
    ).pack(pady=8)

    # Load dashboard by default
    show_dashboard()