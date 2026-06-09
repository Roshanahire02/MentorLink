import tkinter as tk
from tkinter import messagebox
import mysql.connector

# DB Connection
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

cursor = conn.cursor()


def open_ratings(student_id):

    window = tk.Toplevel()
    window.title("Mentor Ratings")
    window.geometry("500x500")

    tk.Label(
        window,
        text="Rate Mentor",
        font=("Arial",14,"bold")
    ).pack(pady=10)

    # Mentor List
    cursor.execute(
        "SELECT mentor_id,name FROM mentors"
    )

    mentors = cursor.fetchall()

    mentor_var = tk.StringVar()
    mentor_var.set("Select Mentor")

    tk.OptionMenu(
        window,
        mentor_var,
        *[
            f"{m[0]} - {m[1]}"
            for m in mentors
        ]
    ).pack(pady=10)

    # Rating
    tk.Label(
        window,
        text="Rating (1-5)"
    ).pack()

    rating_entry = tk.Entry(window)
    rating_entry.pack()

    # Feedback
    tk.Label(
        window,
        text="Feedback"
    ).pack()

    feedback_box = tk.Text(
        window,
        height=5,
        width=40
    )
    feedback_box.pack()

    # Submit Rating
    def submit_rating():

        if mentor_var.get() == "Select Mentor":
            messagebox.showerror(
                "Error",
                "Select Mentor"
            )
            return

        mentor_id = mentor_var.get().split(" - ")[0]
        rating = rating_entry.get()
        feedback = feedback_box.get(
            "1.0",
            tk.END
        ).strip()

        if rating not in ["1","2","3","4","5"]:
            messagebox.showerror(
                "Error",
                "Rating must be 1-5"
            )
            return

        query = """
        INSERT INTO ratings
        (mentor_id,student_id,rating,feedback)
        VALUES (%s,%s,%s,%s)
        """

        cursor.execute(
            query,
            (
                mentor_id,
                student_id,
                rating,
                feedback
            )
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Rating Submitted!"
        )

    # View Ratings
    def view_ratings():

        cursor.execute(
            """
            SELECT mentor_id,
            rating,
            feedback
            FROM ratings
            WHERE student_id=%s
            """,
            (student_id,)
        )

        rows = cursor.fetchall()

        view = tk.Toplevel()
        view.title("My Ratings")

        for row in rows:

            text = (
                f"Mentor ID: {row[0]}\n"
                f"Rating: {row[1]}\n"
                f"Feedback: {row[2]}\n\n"
            )

            tk.Label(
                view,
                text=text,
                justify="left"
            ).pack()

    tk.Button(
        window,
        text="Submit Rating",
        command=submit_rating
    ).pack(pady=10)

    tk.Button(
        window,
        text="View My Ratings",
        command=view_ratings
    ).pack(pady=10)