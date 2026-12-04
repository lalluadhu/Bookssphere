
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import check_password_hash
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

@app.route("/admin")
def dashboard():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM Books")
    total_books = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Members")
    total_members = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Loans WHERE status = 'Borrowed'")
    borrowed_books = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Loans WHERE status = 'Returned'")
    returned_books = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return render_template(
        "index.html",
        total_books=total_books,
        total_members=total_members,
        borrowed_books=borrowed_books,
        returned_books=returned_books
    )
@app.route("/books")
def books():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Books")
    book_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("books.html", books=book_list)
@app.route("/members")
def members():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Members")
    member_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("members.html", members=member_list)

@app.route("/issue", methods=["GET", "POST"])
def issue_book():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    message = ""

    if request.method == "POST":

        book_id = request.form["book_id"]
        member_id = request.form["member_id"]
        issue_date = request.form["issue_date"]
        due_date = request.form["due_date"]

        cursor.execute(
            "SELECT available_copies FROM Books WHERE book_id = %s FOR UPDATE",
            (book_id,)
        )

        book = cursor.fetchone()

        if due_date < issue_date:
            message = "Due date cannot be before issue date."

        elif book and book["available_copies"] > 0:

            cursor.execute("SELECT MAX(loan_id) AS last_id FROM Loans")
            result = cursor.fetchone()

            loan_id = (result["last_id"] or 0) + 1

            cursor.execute(
                """INSERT INTO Loans
                (loan_id, book_id, member_id, issue_date, due_date, status)
                VALUES (%s, %s, %s, %s, %s, 'Borrowed')""",
                (loan_id, book_id, member_id, issue_date, due_date)
            )

            cursor.execute(
                """UPDATE Books
                SET available_copies = available_copies - 1
                WHERE book_id = %s""",
                (book_id,)
            )

            conn.commit()

            message = "Book issued successfully!"

        else:
            message = "Book is not available."

    cursor.execute("SELECT * FROM Books WHERE available_copies > 0")
    book_list = cursor.fetchall()

    cursor.execute("SELECT * FROM Members")
    member_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "issue.html",
        books=book_list,
        members=member_list,
        message=message
    )

@app.route("/return", methods=["GET", "POST"])
def return_book():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    message = ""

    if request.method == "POST":

        loan_id = request.form["loan_id"]
        return_date = request.form["return_date"]

        cursor.execute(
            """SELECT * FROM Loans
            WHERE loan_id = %s AND status = 'Borrowed'
            FOR UPDATE""",
            (loan_id,)
        )

        loan = cursor.fetchone()

        if loan:

            book_id = loan["book_id"]

            if return_date < str(loan["issue_date"]):
                message = "Return date cannot be before issue date."

            else:

                cursor.execute(
                    """UPDATE Loans
                    SET return_date = %s, status = 'Returned'
                    WHERE loan_id = %s""",
                    (return_date, loan_id)
                )

                cursor.execute(
                    """UPDATE Books
                    SET available_copies = available_copies + 1
                    WHERE book_id = %s""",
                    (book_id,)
                )

                conn.commit()

                message = "Book returned successfully!"

        else:
            message = "Invalid loan or book already returned."

    cursor.execute(
        """SELECT Loans.loan_id, Books.Title,
        Members.member_name, Loans.due_date
        FROM Loans
        INNER JOIN Books
        ON Loans.book_id = Books.book_id
        INNER JOIN Members
        ON Loans.member_id = Members.member_id
        WHERE Loans.status = 'Borrowed'"""
    )

    loan_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "return.html",
        loans=loan_list,
        message=message
    )
@app.route("/loans")
def loan_history():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT Loans.loan_id, Books.Title,
        Members.member_name, Loans.issue_date,
        Loans.due_date, Loans.return_date, Loans.status
        FROM Loans
        INNER JOIN Books
        ON Loans.book_id = Books.book_id
        INNER JOIN Members
        ON Loans.member_id = Members.member_id
        ORDER BY Loans.loan_id DESC
    """)

    loan_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("loans.html", loans=loan_list)
@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():

    message = ""

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM Users WHERE username = %s AND role = 'Admin'",
            (username,)
        )

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user and check_password_hash(user["password"], password):

            session.clear()
            session["user_id"] = user["user_id"]
            session["role"] = "Admin"

            return redirect("/admin")

        else:
            message = "Invalid username or password"

    return render_template("admin_login.html", message=message)


@app.route("/student-login", methods=["GET", "POST"])
def student_login():

    message = ""

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM Users WHERE username = %s AND role = 'Student'",
            (username,)
        )

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user and check_password_hash(user["password"], password):

            session.clear()
            session["user_id"] = user["user_id"]
            session["member_id"] = user["member_id"]
            session["role"] = "Student"

            return redirect("/student-dashboard")

        else:
            message = "Invalid username or password"

    return render_template("student_login.html", message=message)
@app.route("/student-dashboard")
def student_dashboard():

    if session.get("role") != "Student":
        return redirect("/student-login")

    member_id = session["member_id"]

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT member_name FROM Members WHERE member_id = %s",
        (member_id,)
    )
    student = cursor.fetchone()

    cursor.execute("SELECT * FROM Books")
    books = cursor.fetchall()

    cursor.execute("""
        SELECT Books.Title, Loans.issue_date,
        Loans.due_date, Loans.return_date, Loans.status
        FROM Loans
        INNER JOIN Books
        ON Loans.book_id = Books.book_id
        WHERE Loans.member_id = %s
    """, (member_id,))

    loans = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "student_dashboard.html",
        student=student,
        books=books,
        loans=loans
    )
@app.before_request
def protect_admin_pages():

    admin_pages = [
        "/admin", "/books", "/members",
        "/issue", "/return", "/loans"
    ]

    if request.path in admin_pages:

        if session.get("role") == "Student":
            return redirect("/student-dashboard")

        if session.get("role") != "Admin":
            return redirect("/admin-login")
@app.route("/logout", methods=["POST"])
def logout():

    session.clear()

    return redirect("/home")
if __name__ == "__main__":
    app.run(debug=True)
