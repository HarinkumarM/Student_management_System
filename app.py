
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Database connection
def connect_db():
    connection = sqlite3.connect("students.db")
    connection.row_factory = sqlite3.Row
    return connection


# Home page
@app.route("/")
def home():
    return "Student Management System is Running!"


# Add student
@app.route("/api/students", methods=["POST"])
def add_student():

    data = request.get_json()

    connection = connect_db()

    connection.execute(
        "INSERT INTO students (id, name, email, department) VALUES (?, ?, ?, ?)",
        (
            data["id"],
            data["name"],
            data["email"],
            data["department"]
        )
    )

    connection.commit()
    connection.close()

    return jsonify({"message": "Student added successfully!"})


# View students
@app.route("/api/students", methods=["GET"])
def get_students():

    connection = connect_db()

    students = connection.execute(
        "SELECT * FROM students"
    ).fetchall()

    connection.close()

    return jsonify([dict(student) for student in students])


# Update student
@app.route("/api/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):

    data = request.get_json()

    connection = connect_db()

    cursor = connection.execute(
        """UPDATE students
        SET name = ?, email = ?, department = ?
        WHERE id = ?""",
        (
            data["name"],
            data["email"],
            data["department"],
            student_id
        )
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    if updated == 0:
        return jsonify({"message": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully!"})


# Delete student
@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):

    connection = connect_db()

    cursor = connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    if deleted == 0:
        return jsonify({"message": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully!"})


if __name__ == "__main__":
    app.run(debug=True)
