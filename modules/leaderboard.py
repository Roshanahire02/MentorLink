import tkinter as tk
from tkinter import ttk
import mysql.connector

# ── Palette ──────────────────────────────────────────────────
BG        = "#0f1117"
SURFACE   = "#1a1d27"
SURFACE2  = "#252836"
BORDER    = "#2e3247"
ACCENT    = "#6c63ff"
TEXT      = "#e8e9f3"
TEXT_DIM  = "#7b7f9e"
GOLD      = "#f5c842"
SILVER    = "#b0b0b0"
BRONZE    = "#cd7f32"

# DB Connection
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = conn.cursor()


def open_leaderboard():
    window = tk.Toplevel()
    window.title("Mentor Leaderboard")
    window.geometry("700x480")
    window.configure(bg=BG)
    window.resizable(True, True)

    # ── Header ───────────────────────────────────────────────
    header = tk.Frame(window, bg=SURFACE, pady=14)
    header.pack(fill="x")
    tk.Label(
        header,
        text="🏆  Mentor Leaderboard",
        font=("Segoe UI", 15, "bold"),
        bg=SURFACE, fg=TEXT
    ).pack(padx=20, anchor="w")
    tk.Label(
        header,
        text="Ranked by average rating",
        font=("Segoe UI", 9),
        bg=SURFACE, fg=TEXT_DIM
    ).pack(padx=20, anchor="w")

    # ── Treeview dark styling via ttk.Style ──────────────────
    style = ttk.Style(window)
    style.theme_use("clam")

    style.configure(
        "Dark.Treeview",
        background=SURFACE,
        foreground=TEXT,
        fieldbackground=SURFACE,
        borderwidth=0,
        rowheight=36,
        font=("Segoe UI", 10),
    )
    style.configure(
        "Dark.Treeview.Heading",
        background=SURFACE2,
        foreground=TEXT_DIM,
        borderwidth=0,
        font=("Segoe UI", 9, "bold"),
        relief="flat",
    )
    style.map(
        "Dark.Treeview",
        background=[("selected", ACCENT)],
        foreground=[("selected", TEXT)],
    )
    style.map(
        "Dark.Treeview.Heading",
        background=[("active", BORDER)],
    )

    # ── Table frame ──────────────────────────────────────────
    table_frame = tk.Frame(
        window, bg=BORDER,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    table_frame.pack(fill="both", expand=True, padx=16, pady=16)

    columns = ("Rank", "Mentor", "Rating", "Answers")
    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        style="Dark.Treeview",
        selectmode="browse"
    )

    # Column widths & alignment
    col_cfg = {
        "Rank":    (60,  "center"),
        "Mentor":  (280, "w"),
        "Rating":  (130, "center"),
        "Answers": (130, "center"),
    }
    for col, (width, anchor) in col_cfg.items():
        table.heading(col, text=col)
        table.column(col, width=width, anchor=anchor, stretch=(col == "Mentor"))

    # Scrollbar
    sb = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=sb.set)
    table.pack(side="left", fill="both", expand=True)
    sb.pack(side="right", fill="y")

    # ── Query ────────────────────────────────────────────────
    cursor.execute("""
        SELECT
            mentors.name,
            IFNULL(AVG(ratings.rating), 0),
            COUNT(DISTINCT answers.answer_id)
        FROM mentors
        LEFT JOIN ratings ON mentors.mentor_id = ratings.mentor_id
        LEFT JOIN answers ON mentors.mentor_id = answers.mentor_id
        GROUP BY mentors.mentor_id
        ORDER BY AVG(ratings.rating) DESC
    """)
    rows = cursor.fetchall()

    rank_medals = {1: "🥇", 2: "🥈", 3: "🥉"}

    # Alternating row tags
    table.tag_configure("odd",  background=SURFACE)
    table.tag_configure("even", background=SURFACE2)
    table.tag_configure("gold",   background="#2a2410", foreground=GOLD)
    table.tag_configure("silver", background="#1e1e1e", foreground=SILVER)
    table.tag_configure("bronze", background="#221a10", foreground=BRONZE)

    for i, row in enumerate(rows, start=1):
        medal = rank_medals.get(i, str(i))
        score = round(float(row[1]), 2)

        # Star string
        filled = round(score)
        stars  = "★" * filled + "☆" * (5 - filled) + f"  {score}"

        if   i == 1: tag = "gold"
        elif i == 2: tag = "silver"
        elif i == 3: tag = "bronze"
        else:        tag = "odd" if i % 2 != 0 else "even"

        table.insert(
            "", "end",
            values=(medal, row[0], stars, row[2]),
            tags=(tag,)
        )

    # ── Footer stat bar ──────────────────────────────────────
    footer = tk.Frame(window, bg=SURFACE, pady=8)
    footer.pack(fill="x", side="bottom")
    tk.Label(
        footer,
        text=f"Showing {len(rows)} mentor{'s' if len(rows) != 1 else ''}",
        font=("Segoe UI", 9),
        bg=SURFACE, fg=TEXT_DIM
    ).pack(padx=20, anchor="w")
