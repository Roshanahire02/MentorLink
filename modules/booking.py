import tkinter as tk
from tkinter import messagebox
import mysql.connector

# ── Palette ─────────────────────────────────────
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

# ── Database ────────────────────────────────────
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

cursor = conn.cursor()


# ── Button Style ────────────────────────────────
def style_btn(btn, bg=ACCENT):
    btn.configure(
        bg=bg,
        fg=TEXT,
        activebackground=ACCENT_H,
        activeforeground=TEXT,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", 10, "bold"),
        padx=14,
        pady=8
    )


# ── Entry Widget ────────────────────────────────
def make_entry(parent, placeholder):

    frame = tk.Frame(
        parent,
        bg=BORDER,
        highlightthickness=1,
        highlightbackground=BORDER
    )

    entry = tk.Entry(
        frame,
        bg=SURFACE2,
        fg=TEXT_DIM,
        insertbackground=TEXT,
        relief="flat",
        bd=0,
        font=("Segoe UI",10),
        width=32
    )

    entry.pack(ipady=8, padx=2, pady=2)
    entry.insert(0, placeholder)

    def focus_in(e):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.configure(fg=TEXT)

    def focus_out(e):
        if entry.get().strip() == "":
            entry.insert(0, placeholder)
            entry.configure(fg=TEXT_DIM)

    entry.bind("<FocusIn>", focus_in)
    entry.bind("<FocusOut>", focus_out)

    return frame, entry


# ── Main Booking Window ─────────────────────────
def open_booking(student_id):

    booking = tk.Toplevel()
    booking.title("MentorLink Booking")
    booking.geometry("520x580")
    booking.configure(bg=BG)
    booking.resizable(False, False)

    # Header
    header = tk.Frame(
        booking,
        bg=SURFACE,
        height=70
    )
    header.pack(fill="x")

    tk.Label(
        header,
        text="📅 Book Mentor Session",
        bg=SURFACE,
        fg=TEXT,
        font=("Segoe UI",16,"bold")
    ).pack(
        anchor="w",
        padx=20,
        pady=18
    )

    # Main Card
    card = tk.Frame(
        booking,
        bg=SURFACE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    card.pack(
        fill="x",
        padx=20,
        pady=20,
        ipadx=10,
        ipady=15
    )

    def label(text):
        tk.Label(
            card,
            text=text,
            bg=SURFACE,
            fg=TEXT_DIM,
            font=("Segoe UI",9)
        ).pack(
            anchor="w",
            padx=16,
            pady=(10,2)
        )

    # Mentor List
    cursor.execute(
        "SELECT mentor_id,name FROM mentors"
    )

    mentors = cursor.fetchall()

    mentor_var = tk.StringVar()
    mentor_var.set("Select Mentor")

    mentor_options = [
        f"{m[0]} - {m[1]}"
        for m in mentors
    ]

    label("MENTOR")

    mentor_frame = tk.Frame(
        card,
        bg=SURFACE2,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    mentor_frame.pack(
        fill="x",
        padx=16
    )

    mentor_menu = tk.OptionMenu(
        mentor_frame,
        mentor_var,
        *mentor_options
    )

    mentor_menu.configure(
        bg=SURFACE2,
        fg=TEXT,
        activebackground=ACCENT,
        activeforeground=TEXT,
        relief="flat",
        bd=0,
        font=("Segoe UI",10),
        width=30
    )

    mentor_menu["menu"].configure(
        bg=SURFACE2,
        fg=TEXT,
        activebackground=ACCENT,
        activeforeground=TEXT
    )

    mentor_menu.pack(
        fill="x",
        ipady=5
    )

    # Date
    label("SESSION DATE")

    date_frame, date_entry = make_entry(
        card,
        "YYYY-MM-DD"
    )

    date_frame.pack(
        fill="x",
        padx=16
    )

    # Time
    label("SESSION TIME")

    time_frame, time_entry = make_entry(
        card,
        "HH:MM"
    )

    time_frame.pack(
        fill="x",
        padx=16
    )

    # Book Session
    def book_session():

        if mentor_var.get() == "Select Mentor":
            messagebox.showerror(
                "Missing",
                "Select mentor"
            )
            return

        date = date_entry.get()
        time = time_entry.get()

        if (
            date == "YYYY-MM-DD"
            or
            time == "HH:MM"
        ):
            messagebox.showerror(
                "Missing",
                "Enter date and time"
            )
            return

        mentor_id = mentor_var.get().split(" - ")[0]

        cursor.execute("""
            INSERT INTO bookings
            (
            student_id,
            mentor_id,
            session_date,
            session_time,
            status
            )
            VALUES (%s,%s,%s,%s,%s)
        """,
        (
            student_id,
            mentor_id,
            date,
            time,
            "Booked"
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Session booked successfully ✓"
        )

        # Reset
        mentor_var.set("Select Mentor")
        date_entry.delete(0, tk.END)
        date_entry.insert(0, "YYYY-MM-DD")

        time_entry.delete(0, tk.END)
        time_entry.insert(0, "HH:MM")

    btn = tk.Button(
        card,
        text="Confirm Booking",
        command=book_session
    )

    style_btn(btn)

    btn.pack(
        pady=18,
        padx=16,
        anchor="e"
    )

    # View Bookings
    def view_bookings():

        cursor.execute("""
            SELECT mentors.name,
            session_date,
            session_time,
            status
            FROM bookings
            JOIN mentors
            ON bookings.mentor_id=
            mentors.mentor_id
            WHERE student_id=%s
        """,
        (student_id,)
        )

        rows = cursor.fetchall()

        view = tk.Toplevel()
        view.title("My Bookings")
        view.geometry("520x450")
        view.configure(bg=BG)

        tk.Label(
            view,
            text="My Bookings",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI",14,"bold")
        ).pack(pady=12)

        canvas = tk.Canvas(
            view,
            bg=BG,
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            view,
            orient="vertical",
            command=canvas.yview
        )

        frame = tk.Frame(
            canvas,
            bg=BG
        )

        frame.bind(
            "<Configure>",
            lambda e:
            canvas.configure(
                scrollregion=
                canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0,0),
            window=frame,
            anchor="nw"
        )

        canvas.configure(
            yscrollcommand=
            scrollbar.set
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        for row in rows:

            card = tk.Frame(
                frame,
                bg=SURFACE,
                highlightbackground=BORDER,
                highlightthickness=1
            )

            card.pack(
                fill="x",
                padx=12,
                pady=6,
                ipadx=8,
                ipady=8
            )

            tk.Label(
                card,
                text=f"Mentor: {row[0]}",
                bg=SURFACE,
                fg=TEXT,
                font=("Segoe UI",10,"bold")
            ).pack(anchor="w", padx=10)

            tk.Label(
                card,
                text=f"Date: {row[1]}",
                bg=SURFACE,
                fg=TEXT_DIM
            ).pack(anchor="w", padx=10)

            tk.Label(
                card,
                text=f"Time: {row[2]}",
                bg=SURFACE,
                fg=TEXT_DIM
            ).pack(anchor="w", padx=10)

            color = (
                SUCCESS
                if row[3]=="Booked"
                else ERROR
            )

            tk.Label(
                card,
                text=f"● {row[3]}",
                bg=SURFACE,
                fg=color,
                font=("Segoe UI",9,"bold")
            ).pack(
                anchor="e",
                padx=10
            )

    view_btn = tk.Button(
        booking,
        text="View My Bookings",
        command=view_bookings
    )

    style_btn(
        view_btn,
        bg=SURFACE2
    )

    view_btn.pack(pady=8)