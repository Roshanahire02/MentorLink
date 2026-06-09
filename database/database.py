import mysql.connector

try:
    from config import *
    conn = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

    cursor = conn.cursor()
    print("Database Connected Successfully!")

except Exception as e:
    print("Error:", e)