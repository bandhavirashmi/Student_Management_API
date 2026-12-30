from flask import Flask, request, jsonify
import sqlite3
from functools import wraps

app = Flask(__name__)

# Demo key for local learning only. Do not use a hard-coded key in production.
API_KEY = "student123"
DATABASE = "students.db"


def get_db():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    """Create the students table if it does not already exist."""
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                course TEXT NOT NULL
            )
        """)


def authenticate(func):
    """Require the demo API key in the x-api-key request header."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = request.headers.get("x-api-key")
        if key != API_KEY:
            return jsonify({"error": "Unauthorized: invalid or missing API key"}), 401
        return func(*args, **kwargs)
    return wrapper


def validate_student(data):
    """Validate the JSON body and return (cleaned_data, error_message)."""
    if not isinstance(data, dict):
        return None, "A JSON object is required."

    fields = ("name", "email", "course")
    cleaned = {}

    for field in fields:
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            return None, f"'{field}' is required and must be a non-empty string."
        cleaned[field] = value.strip()

    if "@" not in cleaned["email"] or "." not in cleaned["email"].split("@")[-1]:
        return None, "Please provide a valid email address."

    return cleaned, None


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Student Management REST API",
        "endpoints": {
            "GET /students": "List all students",
            "POST /students": "Add a student",
            "GET /students/<id>": "Get one student",
            "PUT /students/<id>": "Update a student",
            "DELETE /students/<id>": "Delete a student"
        }
    })


@app.route("/students", methods=["GET"])
@authenticate
def get_students():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM students ORDER BY id").fetchall()
    return jsonify([dict(row) for row in rows]), 200


@app.route("/students", methods=["POST"])
@authenticate
def add_student():
    data, error = validate_student(request.get_json(silent=True))
    if error:
        return jsonify({"error": error}), 400

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
            (data["name"], data["email"], data["course"])
        )
        student_id = cursor.lastrowid

    return jsonify({
        "message": "Student added successfully",
        "id": student_id
    }), 201


@app.route("/students/<int:student_id>", methods=["GET"])
@authenticate
def get_student(student_id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()

    if row is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(dict(row)), 200


@app.route("/students/<int:student_id>", methods=["PUT"])
@authenticate
def update_student(student_id):
    data, error = validate_student(request.get_json(silent=True))
    if error:
        return jsonify({"error": error}), 400

    with get_db() as conn:
        cursor = conn.execute(
            """UPDATE students
               SET name = ?, email = ?, course = ?
               WHERE id = ?""",
            (data["name"], data["email"], data["course"], student_id)
        )

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully"}), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
@authenticate
def delete_student(student_id):
    with get_db() as conn:
        cursor = conn.execute(
            "DELETE FROM students WHERE id = ?", (student_id,)
        )

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"}), 200


if __name__ == "__main__":
    create_table()
    # Debug mode is convenient for local learning; keep it off in production.
    app.run(host="127.0.0.1", port=5000, debug=True)
