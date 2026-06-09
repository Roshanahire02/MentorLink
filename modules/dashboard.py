import customtkinter as ctk
from qa_forum import open_qa
from booking import open_booking
from resources import open_resources
from ratings import open_ratings
from analytics import open_analytics
from leaderboard import open_leaderboard

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def open_dashboard(username, student_id):

    dashboard = ctk.CTk()
    dashboard.title("MentorLink")
    dashboard.geometry("900x600")

    # Header
    title = ctk.CTkLabel(
        dashboard,
        text="MentorLink Dashboard",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=20)

    welcome = ctk.CTkLabel(
        dashboard,
        text=f"Welcome, {username}",
        font=("Arial",18)
    )
    welcome.pack(pady=10)

    # Button Frame
    frame = ctk.CTkFrame(
        dashboard,
        width=700,
        height=400
    )
    frame.pack(pady=20)

    btn_style = {
        "width":220,
        "height":50,
        "corner_radius":15,
        "font":("Arial",15,"bold")
    }

    ctk.CTkButton(
        frame,
        text="Q&A Forum",
        command=lambda: open_qa(student_id),
        **btn_style
    ).grid(row=0,column=0,padx=20,pady=20)

    ctk.CTkButton(
        frame,
        text="Booking",
        command=lambda: open_booking(student_id),
        **btn_style
    ).grid(row=0,column=1,padx=20,pady=20)

    ctk.CTkButton(
        frame,
        text="Ratings",
        command=lambda: open_ratings(student_id),
        **btn_style
    ).grid(row=1,column=0,padx=20,pady=20)

    ctk.CTkButton(
        frame,
        text="Analytics",
        command=open_analytics,
        **btn_style
    ).grid(row=1,column=1,padx=20,pady=20)

    ctk.CTkButton(
        frame,
        text="Leaderboard",
        command=open_leaderboard,
        **btn_style
    ).grid(row=2,column=0,padx=20,pady=20)

    ctk.CTkButton(
        frame,
        text="Resources",
        command=open_resources,
        **btn_style
    ).grid(row=2,column=1,padx=20,pady=20)

    ctk.CTkButton(
        dashboard,
        text="Logout",
        fg_color="red",
        hover_color="#990000",
        width=220,
        height=50,
        corner_radius=15,
        command=dashboard.destroy
    ).pack(pady=20)

    dashboard.mainloop()