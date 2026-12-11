 member-3-gui
from Backend.database import get_connection


def generate_student_id():

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT student_id
        FROM students
        ORDER BY CAST(SUBSTR(student_id, 3) AS INTEGER) DESC
        LIMIT 1
    """)

    result = cursor.fetchone()
    if result:
        last_student_id = result["student_id"]
        last_student_id = last_student_id[2:]
        last_student_id = int(last_student_id)
    else:
        last_student_id = 0

    last_student_id += 1
    last_student_id = str(last_student_id)
    last_student_id = "ST" + last_student_id.zfill(3)

    conn.close()

    return last_student_id


def validate_student(first, last, gender, mobile):

    first = first.strip()
    last = last.strip()

    if not first:
        return False, "First name is required"

    if not last:
        return False, "Last name is required"

    if gender not in ("Male", "Female"):
        return False, "Invalid gender"

    if not mobile.startswith("01") or len(mobile) != 11 or not mobile.isdigit():
        return False, "Invalid mobile number"

    return True, "Valid data"


def add_student(first, last, gender, mobile):

    is_valid, message = validate_student(first, last, gender, mobile)

    if not is_valid:
        return False, message

    first = first.strip()
    last = last.strip()

    student_id = generate_student_id()
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO students
        (student_id, first_name, last_name, gender, mobile)
        VALUES (?, ?, ?, ?, ?)
    """,
        (student_id, first, last, gender, mobile),
    )

    conn.commit()
    conn.close()

    return True, "Student added successfully"


def get_all_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM STUDENTS")
    result = cursor.fetchall()

    conn.close()

    return result


def get_student_by_id(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM students 
        WHERE student_id = ?
        """,
        (student_id,),
    )
    result = cursor.fetchone()

    conn.close()

    return result


def search_students(keyword):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
           SELECT * FROM students
           WHERE first_name LIKE ?
           OR last_name LIKE ?
           OR student_id LIKE ?
       """,
        (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"),
    )

    result = cursor.fetchall()

    conn.close()

    return result


def update_student(student_id, first, last, gender, mobile):

    is_valid, message = validate_student(first, last, gender, mobile)

    if not is_valid:
        return False, message

    first = first.strip()
    last = last.strip()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
           UPDATE students
           SET first_name = ?,
               last_name = ?,
               gender = ?,
               mobile = ?
           WHERE student_id = ?    
       """,
        (first, last, gender, mobile, student_id),
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False, "Student not found"

    conn.close()
    return True, "Student data updated successfully"


def delete_student(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
          DELETE FROM students
          WHERE student_id = ?
       """,
        (student_id,),
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False, "Student not found"

    conn.close()
    return True, "Student deleted successfully"


def student_exists(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
           SELECT 1 FROM students
           WHERE student_id = ?
       """,
        (student_id,),
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def count_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")

    result = cursor.fetchone()

    conn.close()

    return result[0]

from Backend.database import get_connection


def generate_student_id():

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT student_id
        FROM students
        ORDER BY CAST(SUBSTR(student_id, 3) AS INTEGER) DESC
        LIMIT 1
    """)

    result = cursor.fetchone()
    if result:
        last_student_id = result["student_id"]
        last_student_id = last_student_id[2:]
        last_student_id = int(last_student_id)
    else:
        last_student_id = 0

    last_student_id += 1
    last_student_id = str(last_student_id)
    last_student_id = "ST" + last_student_id.zfill(3)

    conn.close()

    return last_student_id


def validate_student(first, last, gender, mobile):

    first = first.strip()
    last = last.strip()

    if not first:
        return False, "First name is required"

    if not last:
        return False, "Last name is required"

    if gender not in ("Male", "Female"):
        return False, "Invalid gender"

    if not mobile.startswith("01") or len(mobile) != 11 or not mobile.isdigit():
        return False, "Invalid mobile number"

    return True, "Valid data"


def add_student(first, last, gender, mobile):

    is_valid, message = validate_student(first, last, gender, mobile)

    if not is_valid:
        return False, message

    first = first.strip()
    last = last.strip()

    student_id = generate_student_id()
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (student_id, first_name, last_name, gender, mobile)
        VALUES (?, ?, ?, ?, ?)
    """, (student_id, first, last, gender, mobile))

    conn.commit()
    conn.close()

    return True, "Student added successfully"


def get_all_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM STUDENTS")
    result = cursor.fetchall()

    conn.close()

    return result


def get_student_by_id(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
           SELECT * FROM students 
           WHERE student_id = ?
       """, (student_id,))
    result = cursor.fetchone()

    conn.close()

    return result


def search_students(keyword):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
           SELECT * FROM students
           WHERE first_name LIKE ?
           OR last_name LIKE ?
           OR student_id LIKE ?
       """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))

    result = cursor.fetchall()

    conn.close()

    return result


def update_student(student_id, first, last, gender, mobile):

    is_valid, message = validate_student(first, last, gender, mobile)

    if not is_valid:
        return False, message

    first = first.strip()
    last = last.strip()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
           UPDATE students
           SET first_name = ?,
               last_name = ?,
               gender = ?,
               mobile = ?
           WHERE student_id = ?    
       """, (first, last, gender, mobile, student_id))

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False, "Student not found"

    conn.close()
    return True, "Student data updated successfully"


def delete_student(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
          DELETE FROM students
          WHERE student_id = ?
       """, (student_id,))

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False, "Student not found"

    conn.close()
    return True, "Student deleted successfully"


def student_exists(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
           SELECT 1 FROM students
           WHERE student_id = ?
       """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    return result is not None


def count_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")

    result = cursor.fetchone()

    conn.close()

    return result[0]
 main
