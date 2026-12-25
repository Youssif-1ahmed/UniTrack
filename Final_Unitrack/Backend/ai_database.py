import sqlite3
from Backend.database import DB_PATH


def get_ai_database_context():

    # Open the database in read-only mode
    database_path = DB_PATH.replace("\\", "/")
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

    # ==========================================
    # يوسف عدّل هنا: قراءة درجات الطلاب والتقييمات
    # ==========================================
    cursor.execute("""
        SELECT
            students.student_id,
            students.first_name,
            students.last_name,
            courses.course_name,
            assessments.assessment_type,
            assessments.max_score,
            grades.score

        FROM grades

        JOIN enrollments
            ON grades.enrollment_id = enrollments.enrollment_id

        JOIN students
            ON enrollments.student_id = students.student_id

        JOIN courses
            ON enrollments.course_id = courses.course_id

        JOIN assessments
            ON grades.assessment_id = assessments.assessment_id

        ORDER BY students.student_id, courses.course_name
    """)

    grades_data = cursor.fetchall()

    # Close database connection
    conn.close()

    context = "University database information:\n"
    context += "Total students: " + str(total_students) + "\n"
    context += "Total courses: " + str(total_courses) + "\n"
    context += "Total enrollments: " + str(total_enrollments) + "\n"

    context += "\nStudents by gender:\n"
    for row in gender_result:
        context += str(row["gender"]) + ": " + str(row["total"]) + "\n"

    context += "\nStudent list:\n"
    for student in students:
        name = student["first_name"] + " " + student["last_name"]
        context += name + " - " + student["student_id"] + "\n"

    context += "\nCourses list:\n"
    for course in courses:
        context += course["course_name"] + "\n"

    # ==========================================
    # يوسف عدّل هنا: إضافة الدرجات إلى AI Context
    # ==========================================
    context += "\nStudent Academic Grades:\n"

    for row in grades_data:
        student_name = row["first_name"] + " " + row["last_name"]

        context += (
            "Student: "
            + student_name
            + " | ID: "
            + str(row["student_id"])
            + " | Course: "
            + str(row["course_name"])
            + " | Assessment: "
            + str(row["assessment_type"])
            + " | Score: "
            + str(row["score"])
            + " / "
            + str(row["max_score"])
            + "\n"
        )

    return context


if __name__ == "__main__":
    result = get_ai_database_context()

    print("ST001 DATA:")
    for line in result.splitlines():
        if "ST001" in line:
            print(line)
