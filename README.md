# MentorLink – Student Mentorship & Career Guidance Platform

A desktop-based mentorship platform developed using Python, CustomTkinter, and MySQL that connects students with mentors for career guidance, doubt solving, session booking, and resource sharing.

## Project Overview

MentorLink helps students seek guidance from experienced mentors through a structured platform that includes:

- Q&A Forum
- Mentor Session Booking
- Mentor Ratings
- Resource Sharing
- Analytics Dashboard
- Leaderboard System
- Admin Management Panel

The project was developed as a practical implementation of database management, GUI development, and software engineering concepts.

---

## Features

### Student Module
- Student Registration & Login
- Ask Questions
- View Mentor Answers
- Book Mentor Sessions
- Access Learning Resources
- Rate Mentors

### Mentor Module
- Answer Student Questions
- Share Guidance & Resources

### Admin Module
- View Registered Students
- Approve Questions
- Monitor Platform Activity
- Analytics Dashboard
- Leaderboard Management

---

## Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Application Development |
| CustomTkinter | Modern GUI |
| MySQL | Database |
| Matplotlib | Analytics & Charts |
| SQL | Data Management |

---

## Screenshots

### Login Page

![Login](assets/screenshots/login.png)

### Dashboard

![Dashboard](assets/screenshots/dashboard.png)

### Session Booking

![Booking](assets/screenshots/booking.png)

### Admin Panel

![Admin](assets/screenshots/admin_panel.png)

### Analytics Dashboard

![Analytics](assets/screenshots/analytics.png)

---

## Database Structure

Main Tables:

- students
- mentors
- questions
- answers
- bookings
- ratings
- resources

Database schema is available in:

```text
database/mentorlink_schema.sql
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/MentorLink.git
```

### Navigate

```bash
cd MentorLink
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Database

Create:

```python
config.py
```

using:

```python
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "your_password"
DB_NAME = "mentorlink_db"
```

### Run Project

```bash
python login_gui.py
```

---

## Learning Outcomes

- GUI Design using CustomTkinter
- Database Design using MySQL
- CRUD Operations
- Software Engineering Practices
- Data Visualization
- Project Documentation
- Version Control using Git & GitHub

---

## Future Enhancements

- Web Version using Flask
- Video Mentorship Sessions
- Email Notifications
- AI-Powered Mentor Recommendations
- Resume Review System

---

## Author

Roshan

B.Tech Data Science Engineering

Academic Project – MentorLink