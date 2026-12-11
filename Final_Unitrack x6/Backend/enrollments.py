 member-3-gui
import sqlite3
from Backend.database import get_connection


def enroll_student(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
              INSERT INTO enrollments (student_id, course_id)
              VALUES (?, ?
            )""",
            (student_id, course_id),
        )
        conn.commit()
        return cursor.lastrowid

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def unenroll_student(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
               DELETE FROM enrollments
               WHERE student_id = ? AND course_id = ?       
             """,
            (student_id, course_id),
        )

        conn.commit()

        if cursor.rowcount == 0:
            return False

        return True

    finally:
        conn.close()


def is_enrolled(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
              SELECT 1 FROM ENROLLMENTS
              WHERE student_id = ? AND course_id = ?
            """,
            (student_id, course_id),
        )
        result = cursor.fetchone()

        return result is not None

    finally:
        conn.close()


def get_student_courses(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
               SELECT courses.*
               FROM enrollments
               JOIN courses
               ON enrollments.course_id = courses.course_id
               WHERE enrollments.student_id = ?
             """,
            (student_id,),
        )

        result = cursor.fetchall()

        return result

    finally:
        conn.close()


def get_course_students(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
               SELECT students.*
               FROM enrollments
               JOIN students
               ON enrollments.student_id = students.student_id
               WHERE enrollments.course_id = ?
             """,
            (course_id,),
        )

        result = cursor.fetchall()

        return result

    finally:
        conn.close()


def get_enrollment_id(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
               SELECT enrollment_id
               FROM enrollments
               WHERE student_id = ? AND course_id = ? 
             """,
            (student_id, course_id),
        )

        result = cursor.fetchone()

        if result:
            return result["enrollment_id"]

        return None

    finally:
        conn.close()
=======
import sqlite3
from Backend.database import get_connection


def enroll_student(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
              INSERT INTO enrollments (student_id, course_id)
              VALUES (?, ?
            )""", (student_id, course_id))
        conn.commit()
        return cursor.lastrowid

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def unenroll_student(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
               DELETE FROM enrollments
               WHERE student_id = ? AND course_id = ?       
             """, (student_id, course_id))

        conn.commit()

        if cursor.rowcount == 0:
                return False

        return True

    finally:
        conn.close()


def is_enrolled(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
              SELECT 1 FROM ENROLLMENTS
              WHERE student_id = ? AND course_id = ?
            """, (student_id, course_id))
        result = cursor.fetchone()

        return result is not None

    finally:
        conn.close()


def get_student_courses(student_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
               SELECT courses.*
               FROM enrollments
               JOIN courses
               ON enrollments.course_id = courses.course_id
               WHERE enrollments.student_id = ?
             """, (student_id,))

        result = cursor.fetchall()

        return result

    finally:
        conn.close()


def get_course_students(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
               SELECT students.*
               FROM enrollments
               JOIN students
               ON enrollments.student_id = students.student_id
               WHERE enrollments.course_id = ?
             """, (course_id,))

        result = cursor.fetchall()

        return result

    finally:
        conn.close()


def get_enrollment_id(student_id, course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
               SELECT enrollment_id
               FROM enrollments
               WHERE student_id = ? AND course_id = ? 
             """, (student_id, course_id))

        result = cursor.fetchone()

        if result:
            return result["enrollment_id"]

        return None

    finally:
        conn.close()
 main
