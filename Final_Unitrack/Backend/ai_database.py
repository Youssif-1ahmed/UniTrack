import sqlite3
from Backend.database import DB_PATH


def get_ai_database_context():

    # Open the database in read-only mode
    database_path = DB_PATH.replace("\\\\", "/")
    conn = sqlite3.connect("file:" + database_path + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) AS total FROM students")
    total_students = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM courses")
    total_courses = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) AS total FROM enrollments")
    total_enrollments = cursor.fetchone()["total"]

    cursor.execute("""
        SELECT gender, COUNT(*) AS total
        FROM students
        GROUP BY gender
    """)
    gender_result = cursor.fetchall()

    cursor.execute("""
        SELECT student_id, first_name, last_name
        FROM students
        ORDER BY first_name
        LIMIT 30
    """)
    students = cursor.fetchall()

    cursor.execute("""
        SELECT course_name
        FROM courses
        ORDER BY course_name
    """)
    courses = cursor.fetchall()

    conn.close()

    # Prepare the information as normal text for the AI
    context = "University database information:\\n"
    context += "Total students: " + str(total_students) + "\\n"
    context += "Total courses: " + str(total_courses) + "\\n"
    context += "Total enrollments: " + str(total_enrollments) + "\\n"

    context += "\\nStudents by gender:\\n"
    for row in gender_result:
        context += str(row["gender"]) + ": " + str(row["total"]) + "\\n"

    context += "\\nStudent list:\\n"
    for student in students:
        name = student["first_name"] + " " + student["last_name"]
        context += name + " - " + student["student_id"] + "\\n"

    context += "\\nCourses list:\\n"
    for course in courses:
        context += course["course_name"] + "\\n"

    return context
