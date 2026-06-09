import tkinter as tk
import mysql.connector
import webbrowser

# ── Palette ──────────────────────────────────────────────────
BG        = "#0f1117"
SURFACE   = "#1a1d27"
SURFACE2  = "#252836"
BORDER    = "#2e3247"
ACCENT    = "#6c63ff"
ACCENT_H  = "#857dff"
TEXT      = "#e8e9f3"
TEXT_DIM  = "#7b7f9e"

CATEGORY_COLORS = {
    "Video":   "#ff9a3c",
    "Article": "#3dd68c",
    "Course":  ACCENT,
    "Book":    "#ff5c7a",
    "Tool":    "#f5c842",
}

# DB Connection
from config import *

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = conn.cursor()


def open_resources():
    window = tk.Toplevel()
    window.title("Learning Resources")
    window.geometry("660x520")
    window.configure(bg=BG)
    window.resizable(True, True)

    # ── Header ───────────────────────────────────────────────
    header = tk.Frame(window, bg=SURFACE, pady=14)
    header.pack(fill="x")
    tk.Label(
        header,
        text="◈  Learning Resources",
        font=("Segoe UI", 15, "bold"),
        bg=SURFACE, fg=TEXT
    ).pack(padx=20, anchor="w")
    tk.Label(
        header,
        text="Browse and open curated learning materials",
        font=("Segoe UI", 9),
        bg=SURFACE, fg=TEXT_DIM
    ).pack(padx=20, anchor="w")

    # ── Scrollable list ──────────────────────────────────────
    canvas = tk.Canvas(window, bg=BG, highlightthickness=0)
    scrollbar = tk.Scrollbar(window, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg=BG)

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=(14, 0), pady=12)
    scrollbar.pack(side="right", fill="y", pady=12)

    # Mouse-wheel scrolling
    def _on_mousewheel(e):
        canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
    canvas.bind_all("<MouseWheel>", _on_mousewheel)

    cursor.execute("SELECT title, link, category FROM resources")
    rows = cursor.fetchall()

    for row in rows:
        title, link, category = row[0], row[1], row[2]
        tag_color = CATEGORY_COLORS.get(category, TEXT_DIM)

        card = tk.Frame(
            scroll_frame, bg=SURFACE,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        card.pack(fill="x", padx=10, pady=5, ipadx=8, ipady=6)

        # Left: tag pill + title
        left = tk.Frame(card, bg=SURFACE)
        left.pack(side="left", fill="x", expand=True, padx=8)

        tag = tk.Label(
            left,
            text=f" {category} ",
            bg=tag_color, fg=BG,
            font=("Segoe UI", 8, "bold"),
            padx=4, pady=1
        )
        tag.pack(side="left", anchor="w")

        tk.Label(
            left,
            text=f"  {title}",
            bg=SURFACE, fg=TEXT,
            font=("Segoe UI", 10),
            anchor="w"
        ).pack(side="left", anchor="w")

        # Right: Open button
        btn = tk.Button(
            card,
            text="Open ↗",
            command=lambda l=link: webbrowser.open(l),
            bg=SURFACE2, fg=ACCENT,
            activebackground=ACCENT,
            activeforeground=TEXT,
            relief="flat", bd=0,
            cursor="hand2",
            font=("Segoe UI", 9, "bold"),
            padx=12, pady=5
        )
        btn.pack(side="right", padx=8)

        # Hover effects on Open button
        btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=ACCENT, fg=TEXT))
        btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=SURFACE2, fg=ACCENT))
