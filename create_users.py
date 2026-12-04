
import mysql.connector
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash
from getpass import getpass
import os

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = conn.cursor()

admin_password = generate_password_hash(
    getpass("Enter admin password: ")
)

student_password = generate_password_hash(
    getpass("Enter student password: ")
)

sql = """
INSERT INTO Users
(user_id, username, password, role, member_id)
VALUES (%s, %s, %s, %s, %s)
"""

cursor.execute(sql, (1, "admin", admin_password, "Admin", None))

cursor.execute(sql, (2, "student1", student_password, "Student", 1))

conn.commit()

cursor.close()
conn.close()

print("Login accounts created successfully!")
