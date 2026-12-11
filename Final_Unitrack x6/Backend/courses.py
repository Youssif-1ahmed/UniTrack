member-3-gui
import sqlite3
from Backend.database import get_connection


def add_course(course_code, course_name):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
           INSERT INTO courses
           (course_code, course_name)
           VALUES(?, ?)
       """, (course_code, course_name))

        conn.commit()
        course_id = cursor.lastrowid

        return course_id

    except sqlite3.IntegrityError:
        return None

    finally:
        conn.close()


def get_all_courses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM courses")

    result = cursor.fetchall()

    conn.close()

    return result


def get_course_by_id(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""SELECT * FROM courses
                      WHERE course_id = ?
         """, (course_id,))

    result = cursor.fetchone()

    conn.close()

    return result


def update_course(course_id, course_code, course_name):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
           UPDATE courses
           SET course_code = ?, course_name = ?
           WHERE course_id = ?
         """, (course_code, course_name, course_id))

    except sqlite3.IntegrityError:
        conn.close()
        return False, "Course code already exists"

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False, "Course not found"

    conn.close()
    return True, "Course updated successfully"


def delete_course(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
           DELETE FROM courses
           WHERE course_id = ? 
       """, (course_id,))

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False

    conn.close()

    return True

import sqlite3
from Backend.database import get_connection


def add_course(course_code, course_name):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
           INSERT INTO courses
           (course_code, course_name)
           VALUES(?, ?)
       """, (course_code, course_name))

        conn.commit()
        course_id = cursor.lastrowid

        return course_id

    except sqlite3.IntegrityError:
        return None

    finally:
        conn.close()


def get_all_courses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM courses")

    result = cursor.fetchall()

    conn.close()

    return result


def get_course_by_id(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""SELECT * FROM courses
                      WHERE course_id = ?
         """, (course_id,))

    result = cursor.fetchone()

    conn.close()

    return result


def update_course(course_id, course_code, course_name):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
           UPDATE courses
           SET course_code = ?, course_name = ?
           WHERE course_id = ?
         """, (course_code, course_name, course_id))

    except sqlite3.IntegrityError:
        conn.close()
        return False, "Course code already exists"

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False, "Course not found"

    conn.close()
    return True, "Course updated successfully"


def delete_course(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
           DELETE FROM courses
           WHERE course_id = ? 
       """, (course_id,))

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return False

    conn.close()

    return True
 main
