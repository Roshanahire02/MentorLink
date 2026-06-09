import tkinter as tk
from tkinter import messagebox
import mysql.connector

# ── Palette ──────────────────────────────────────────────────
BG        = "#0f1117"
SURFACE   = "#1a1d27"
SURFACE2  = "#252836"
BORDER    = "#2e3247"
ACCENT    = "#6c63ff"
ACCENT_H  = "#857dff"
TEXT      = "#e8e9f3"
TEXT_DIM  = "#7b7f9e"
SUCCESS   = "#3dd68c"
ERROR     = "#ff5c7a"
FONT_HEAD = ("Segoe UI", 14, "bold")
FONT_BODY = ("Segoe UI", 10)
FONT_MONO = ("Consolas", 10)

# DB Connection
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = conn.cursor()


def _style_btn(btn, bg=ACCENT, fg=TEXT):
    btn.configure(
        bg=bg, fg=fg,
        activebackground=ACCENT_H,
        activeforeground=TEXT,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", 9, "bold"),
        padx=14, pady=6
    )


def open_answers():
    window = tk.Toplevel()
    window.title("Mentor Answers")
    window.geometry("740x560")
    window.configure(bg=BG)
    window.resizable(True, True)

    # ── Header bar ──────────────────────────────────────────
    header = tk.Frame(window, bg=SURFACE, pady=14)
    header.pack(fill="x")
    tk.Label(
        header,
        text="✦  Approved Questions",
        font=("Segoe UI", 15, "bold"),
        bg=SURFACE, fg=TEXT
    ).pack(padx=20, anchor="w")

    # ── Scrollable area ─────────────────────────────────────
    canvas = tk.Canvas(window, bg=BG, highlightthickness=0)
    scrollbar = tk.Scrollbar(window, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg=BG)

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=(16, 0), pady=12)
    scrollbar.pack(side="right", fill="y")

    cursor.execute("""
        SELECT question_id, question_text
        FROM questions
        WHERE status='Approved'
    """)
    rows = cursor.fetchall()

    for row in rows:
        card = tk.Frame(
            scroll_frame, bg=SURFACE,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        card.pack(fill="x", pady=6, padx=12, ipadx=10, ipady=8)

        # Question label
        q_label = tk.Label(
            card,
            text=f"Q{row[0]}  {row[1]}",
            wraplength=560,
            justify="left",
            bg=SURFACE, fg=TEXT,
            font=FONT_BODY,
            anchor="w"
        )
        q_label.pack(anchor="w", padx=10, pady=(8, 4))

        # Divider
        tk.Frame(card, bg=BORDER, height=1).pack(fill="x", padx=10)

        # Text box
        answer_box = tk.Text(
            card,
            height=3, width=60,
            bg=SURFACE2, fg=TEXT,
            insertbackground=ACCENT,
            relief="flat",
            bd=0,
            font=FONT_MONO,
            padx=8, pady=6,
            wrap="word",
            highlightbackground=BORDER,
            highlightthickness=1
        )
        answer_box.pack(padx=10, pady=8, fill="x")

        # Placeholder
        answer_box.insert("1.0", "Write your answer here…")
        answer_box.configure(fg=TEXT_DIM)

        def _on_focus_in(e):
            if e.widget.get("1.0", "end-1c") == "Write your answer here…":
                e.widget.delete("1.0", tk.END)
                e.widget.configure(fg=TEXT)

        def _on_focus_out(e):
            if e.widget.get("1.0", "end-1c").strip() == "":
                e.widget.insert("1.0", "Write your answer here…")
                e.widget.configure(fg=TEXT_DIM)

        answer_box.bind("<FocusIn>", _on_focus_in)
        answer_box.bind("<FocusOut>", _on_focus_out)

        def submit_answer(qid=row[0], box=answer_box):
            answer = box.get("1.0", tk.END).strip()
            if answer in ("", "Write your answer here…"):
                messagebox.showerror("Error", "Answer cannot be empty")
                return
            cursor.execute("""
                INSERT INTO answers (question_id, mentor_id, answer_text)
                VALUES (%s, %s, %s)
            """, (qid, 1, answer))
            conn.commit()
            messagebox.showinfo("Success", "Answer submitted successfully!")

        btn = tk.Button(card, text="Submit Answer ›", command=submit_answer)
        _style_btn(btn)
        btn.pack(anchor="e", padx=10, pady=(0, 10))
