import tkinter as tk
import mysql.connector
import matplotlib.pyplot as plt
import matplotlib as mpl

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
GOLD      = "#f5c842"

# ── Matplotlib dark theme ────────────────────────────────────
mpl.rcParams.update({
    "figure.facecolor":  "#0f1117",
    "axes.facecolor":    "#1a1d27",
    "axes.edgecolor":    "#2e3247",
    "axes.labelcolor":   "#e8e9f3",
    "axes.titlecolor":   "#e8e9f3",
    "xtick.color":       "#7b7f9e",
    "ytick.color":       "#7b7f9e",
    "text.color":        "#e8e9f3",
    "grid.color":        "#2e3247",
    "grid.linestyle":    "--",
    "font.family":       "Segoe UI",
})

# DB Connection
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = conn.cursor()


def _style_btn(btn, bg=ACCENT):
    btn.configure(
        bg=bg, fg=TEXT,
        activebackground=ACCENT_H,
        activeforeground=TEXT,
        relief="flat", bd=0,
        cursor="hand2",
        font=("Segoe UI", 9, "bold"),
        padx=16, pady=8
    )


def open_analytics():
    window = tk.Toplevel()
    window.title("MentorLink Analytics")
    window.geometry("520x600")
    window.configure(bg=BG)
    window.resizable(False, False)

    # ── Header ──────────────────────────────────────────────
    header = tk.Frame(window, bg=SURFACE, pady=14)
    header.pack(fill="x")
    tk.Label(
        header,
        text="◉  Analytics Dashboard",
        font=("Segoe UI", 15, "bold"),
        bg=SURFACE, fg=TEXT
    ).pack(padx=20, anchor="w")
    tk.Label(
        header,
        text="Platform overview & mentor leaderboard",
        font=("Segoe UI", 9),
        bg=SURFACE, fg=TEXT_DIM
    ).pack(padx=20, anchor="w")

    # ── Stat cards row ───────────────────────────────────────
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM questions")
    total_questions = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM bookings")
    total_bookings = cursor.fetchone()[0]

    stats = [
        ("👤", "Students",  total_students,  ACCENT),
        ("❓", "Questions", total_questions, "#ff9a3c"),
        ("📅", "Bookings",  total_bookings,  SUCCESS),
    ]

    stats_row = tk.Frame(window, bg=BG)
    stats_row.pack(fill="x", padx=16, pady=(16, 4))

    for icon, label, value, color in stats:
        card = tk.Frame(
            stats_row, bg=SURFACE,
            highlightbackground=color,
            highlightthickness=1
        )
        card.pack(side="left", expand=True, fill="both", padx=6, ipady=12)

        tk.Label(card, text=icon,  bg=SURFACE, fg=color,
                 font=("Segoe UI", 18)).pack()
        tk.Label(card, text=str(value), bg=SURFACE, fg=TEXT,
                 font=("Segoe UI", 20, "bold")).pack()
        tk.Label(card, text=label, bg=SURFACE, fg=TEXT_DIM,
                 font=("Segoe UI", 9)).pack()

    # ── Divider ──────────────────────────────────────────────
    tk.Frame(window, bg=BORDER, height=1).pack(fill="x", padx=16, pady=16)

    # ── Leaderboard ──────────────────────────────────────────
    tk.Label(
        window,
        text="🏆  Top Mentors",
        font=("Segoe UI", 12, "bold"),
        bg=BG, fg=TEXT
    ).pack(anchor="w", padx=20, pady=(0, 8))

    cursor.execute("""
        SELECT mentors.name, AVG(ratings.rating)
        FROM ratings
        JOIN mentors ON mentors.mentor_id = ratings.mentor_id
        GROUP BY mentors.name
        ORDER BY AVG(ratings.rating) DESC
    """)
    rows = cursor.fetchall()

    mentor_names  = []
    mentor_scores = []
    rank_colors   = [GOLD, "#b0b0b0", "#cd7f32"]  # gold / silver / bronze

    scroll_frame = tk.Frame(window, bg=BG)
    scroll_frame.pack(fill="x", padx=16)

    for i, row in enumerate(rows):
        mentor_names.append(row[0])
        mentor_scores.append(float(row[1]))

        item = tk.Frame(
            scroll_frame, bg=SURFACE,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        item.pack(fill="x", pady=3, ipadx=10, ipady=6)

        rank_color = rank_colors[i] if i < 3 else TEXT_DIM
        rank_lbl = "#1" if i == 0 else f"#{i+1}"

        left = tk.Frame(item, bg=SURFACE)
        left.pack(side="left", padx=10)
        tk.Label(left, text=rank_lbl, bg=SURFACE, fg=rank_color,
                 font=("Segoe UI", 11, "bold"), width=3).pack()

        tk.Label(item, text=row[0], bg=SURFACE, fg=TEXT,
                 font=("Segoe UI", 10)).pack(side="left", expand=True, anchor="w")

        # Star rating bar (visual)
        score = float(row[1])
        stars = "★" * round(score) + "☆" * (5 - round(score))
        tk.Label(item, text=f"{stars}  {score:.2f}",
                 bg=SURFACE, fg=GOLD,
                 font=("Segoe UI", 10)).pack(side="right", padx=10)

    # ── Chart button ─────────────────────────────────────────
    def show_chart():
        fig, ax = plt.subplots(figsize=(6, 4))
        bar_colors = [
            ACCENT, "#ff9a3c", SUCCESS, "#ff5c7a", GOLD
        ][:len(mentor_names)]
        bars = ax.bar(mentor_names, mentor_scores,
                      color=bar_colors, width=0.5, zorder=2)
        ax.set_xlabel("Mentors", labelpad=10)
        ax.set_ylabel("Avg Rating", labelpad=10)
        ax.set_title("Mentor Leaderboard", pad=14, fontsize=13, fontweight="bold")
        ax.set_ylim(0, 5.5)
        ax.yaxis.grid(True, zorder=0)
        ax.set_axisbelow(True)
        for bar, score in zip(bars, mentor_scores):
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.1,
                    f"{score:.1f}★",
                    ha="center", va="bottom",
                    color=TEXT, fontsize=9)
        plt.tight_layout()
        plt.show()

    btn = tk.Button(window, text="Show Chart  ▶", command=show_chart)
    _style_btn(btn)
    btn.pack(pady=20)
