# BookSphere

**Smart Library Management System**

Explore. Borrow. Discover.

BookSphere is a full-stack academic library management application built with Python, Flask and MySQL. It provides separate Admin and Student portals for managing library operations and browsing books.

## Features

### Admin portal
- Dashboard with book, member and loan statistics
- View books and members
- Issue and return books with inventory updates
- View loan history

### Student portal
- Personalized dashboard
- Search books and check available copies
- View personal borrowing history and due dates

### Authentication
- Separate admin and student login pages
- Password hashing using Werkzeug
- Session-based role restrictions and logout

## Technology stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | MySQL 8 |
| Database connector | mysql-connector-python |
| Configuration | python-dotenv |

## Database design

The database contains four related tables: `books`, `members`, `loans` and `users`. Primary keys use manually assigned integer IDs. Foreign keys connect loans to books and members, and student accounts to members.

## Project structure

```text
BookSphere/
├── static/
├── templates/
├── app.py
├── create_users.py
├── database.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Local installation

1. Install Python 3 and MySQL 8. Start the MySQL server.
2. Download or clone this repository and open a terminal in the project folder.
3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Import `database.sql` using MySQL Workbench on a fresh installation. Do not run the script against an existing database containing important data, as it may drop existing tables.
5. Copy `.env.example` to `.env` and enter your local MySQL credentials. Generate a private Flask secret key with:

   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

   Set `SECRET_KEY` in `.env` to the generated value. Never commit `.env`.
6. After importing the sample members, create the login accounts once:

   ```bash
   python create_users.py
   ```

   Choose your own admin and student passwords when prompted. The setup script creates the usernames `admin` and `student1`.
7. Start the application:

   ```bash
   python app.py
   ```

8. Open http://127.0.0.1:5000 in your browser.

## Local routes

| Page | Route |
|---|---|
| Homepage | `/` |
| Admin login | `/admin-login` |
| Student login | `/student-login` |
| Admin dashboard | `/admin` |
| Student dashboard | `/student-dashboard` |

## Future enhancements

- Student book requests and admin approval
- Book and member registration and editing
- Overdue fine calculation
- Library analytics dashboard

## Author

Adwaith A.

## Project scope

This is an academic project intended for local demonstration and learning. It is not a production deployment or a security-audited application. The database setup uses demonstration records; passwords must be configured locally.
