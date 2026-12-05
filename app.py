from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

DATABASE = "database.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            course TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def index():
    search = request.args.get("search", "").strip()

    conn = get_db_connection()

    students = conn.execute("""
        SELECT * FROM students
        WHERE name LIKE ? OR email LIKE ?
        ORDER BY id DESC
    """, (f"%{search}%", f"%{search}%")).fetchall()

    conn.close()

    return render_template(
        "index.html",
        students=students,
        search=search
    )


@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip()
        course = request.form["course"].strip()
        age = request.form["age"].strip()

        if not all([name, email, course, age]):
            flash("All fields are required.")
            return redirect(url_for("add_student"))

        try:
            age = int(age)

            if not 1 <= age <= 120:
                raise ValueError

            conn = get_db_connection()

            conn.execute("""
                INSERT INTO students (name, email, course, age)
                VALUES (?, ?, ?, ?)
            """, (name, email, course, age))

            conn.commit()
            conn.close()

            flash("Student added successfully!")

            return redirect(url_for("index"))

        except ValueError:
            flash("Enter a valid age between 1 and 120.")

        except sqlite3.IntegrityError:
            flash("This email already exists.")

    return render_template("add_student.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?", (id,)
    ).fetchone()

    if student is None:
        conn.close()
        return "Student not found", 404

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip()
        course = request.form["course"].strip()
        age = request.form["age"].strip()

        try:
            age = int(age)

            if not all([name, email, course]) or not 1 <= age <= 120:
                raise ValueError

            conn.execute("""
                UPDATE students
                SET name=?, email=?, course=?, age=?
                WHERE id=?
            """, (name, email, course, age, id))

            conn.commit()
            conn.close()

            flash("Student updated successfully!")
            return redirect(url_for("index"))

        except ValueError:
            flash("Please enter valid student details.")

        except sqlite3.IntegrityError:
            flash("This email is already used.")

    conn.close()

    return render_template("edit_student.html", student=student)


@app.route("/delete/<int:id>", methods=["POST"])
def delete_student(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    flash("Student deleted successfully!")

    return redirect(url_for("index"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)