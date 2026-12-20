from Backend.database import get_connection


def get_dashboard_data():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM students WHERE gender = ?", ("Male",))
    male_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM students WHERE gender = ?", ("Female",))
    female_students = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM students
        WHERE strftime('%Y-%m', created_at) = strftime('%Y-%m', 'now')
    """)
    students_this_month = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM courses")
    total_courses = cursor.fetchone()[0]

    conn.close()

    return {
        "total_students": total_students,
        "male_students": male_students,
        "female_students": female_students,
        "students_this_month": students_this_month,
        "total_courses": total_courses
    }


def get_monthly_student_registrations():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT strftime('%Y-%m', created_at) AS month,
               COUNT(*) AS total
        FROM students
        GROUP BY strftime('%Y-%m', created_at)
        ORDER BY month
    """)

    result = cursor.fetchall()
    conn.close()

    return result
