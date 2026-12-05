# Student Management System

A web-based Student Management System developed using **Python, Flask, and SQLite**. This application helps manage student information efficiently through a simple and user-friendly interface.

## Features

- **Add Students:** Register new students with their details.
- **View Students:** Display all registered student records.
- **Search Students:** Search students by name or email.
- **Update Records:** Edit existing student information.
- **Delete Students:** Remove student records.
- **Form Validation:** Validate user inputs and prevent duplicate email addresses.
- **Database Integration:** Store student information using SQLite.

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2

## Project Structure

```text
student_management/
│
├── app.py
├── database.db
├── requirements.txt
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add_student.html
│   └── edit_student.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project directory

```bash
cd student_management
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000/
```

The SQLite database and student table are created automatically when the application starts.

## Database Structure

The application uses a SQLite database with the following fields:

| Field | Description |
|---|---|
| id | Unique student ID |
| name | Student name |
| email | Student email address |
| course | Student course |
| age | Student age |

## Learning Outcomes

- Understanding Flask application structure and routing.
- Implementing CRUD operations using Python.
- Connecting Python applications with SQLite databases.
- Working with HTML forms and Jinja2 templates.
- Handling user input and database errors.
- Understanding the request-response cycle in web development.
