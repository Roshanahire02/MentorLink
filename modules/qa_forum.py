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


def open_qa(student_id):

    qa = tk.Toplevel()
    qa.title("MentorLink Q&A")
    qa.geometry("600x550")
    qa.configure(bg="#1E1E1E")

    # Heading
    tk.Label(
        qa,
        text="Ask Your Question",
        font=("Arial",16,"bold"),
        bg="#1E1E1E",
        fg="white"
    ).pack(pady=15)

    # Question Box
    question_box = tk.Text(
        qa,
        height=8,
        width=55,
        font=("Arial",11)
    )
    question_box.pack(pady=10)

    # Submit Question
    def submit_question():

        question = question_box.get(
            "1.0",
            tk.END
        ).strip()

        if question == "":
            messagebox.showerror(
                "Error",
                "Question cannot be empty"
            )
            return

        cursor.execute(
            """
            INSERT INTO questions
            (student_id, question_text, status)
            VALUES (%s,%s,%s)
            """,
            (
                student_id,
                question,
                "Pending"
            )
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Question Submitted!"
        )

        question_box.delete(
            "1.0",
            tk.END
        )

    # View Questions
    def view_questions():

        cursor.execute(
            """
            SELECT question_text,status
            FROM questions
            WHERE student_id=%s
            """,
            (student_id,)
        )

        rows = cursor.fetchall()

        window = tk.Toplevel()
        window.title("My Questions")
        window.geometry("500x400")

        for row in rows:

            text = (
                f"Question:\n{row[0]}\n"
                f"Status: {row[1]}\n\n"
            )

            tk.Label(
                window,
                text=text,
                justify="left",
                wraplength=450
            ).pack(pady=5)

    # View Answers
    def view_answers():

        cursor.execute("""
            SELECT questions.question_text,
                   answers.answer_text
            FROM answers
            JOIN questions
            ON answers.question_id =
               questions.question_id
            WHERE questions.student_id=%s
        """,
        (student_id,)
        )

        rows = cursor.fetchall()

        window = tk.Toplevel()
        window.title("Mentor Answers")
        window.geometry("500x400")

        for row in rows:

            text = (
                f"Question:\n{row[0]}\n\n"
                f"Answer:\n{row[1]}\n\n"
            )

            tk.Label(
                window,
                text=text,
                justify="left",
                wraplength=450
            ).pack(pady=5)

    # Buttons Frame
    btn_frame = tk.Frame(
        qa,
        bg="#1E1E1E"
    )
    btn_frame.pack(pady=20)

    # Submit Button
    tk.Button(
        btn_frame,
        text="Submit Question",
        width=18,
        bg="#3498DB",
        fg="white",
        font=("Arial",10,"bold"),
        command=submit_question
    ).grid(row=0,column=0,padx=10)

    # View Questions
    tk.Button(
        btn_frame,
        text="View My Questions",
        width=18,
        bg="#2ECC71",
        fg="white",
        font=("Arial",10,"bold"),
        command=view_questions
    ).grid(row=0,column=1,padx=10)

    # View Answers
    tk.Button(
        btn_frame,
        text="View Answers",
        width=18,
        bg="#9B59B6",
        fg="white",
        font=("Arial",10,"bold"),
        command=view_answers
    ).grid(row=0,column=2,padx=10)