member-3-gui
import sqlite3
from Backend.database import get_connection


def add_assessment(course_id, assessment_type, max_score):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
              INSERT INTO assessments
              (course_id, assessment_type, max_score)
              VALUES (?, ?, ?)
            """, (course_id, assessment_type, max_score))

        conn.commit()

        assessment_id = cursor.lastrowid

        return assessment_id

    except sqlite3.IntegrityError:
        return None

    finally:
        conn.close()


def get_assessments_by_course(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""SELECT * FROM assessments
              WHERE course_id = ?
             """, (course_id,))

        result = cursor.fetchall()
        return result

    finally:
        conn.close()


def update_assessment(assessment_id, assessment_type, max_score):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
               UPDATE assessments
               SET assessment_type = ?, max_score = ?
               WHERE assessment_id = ?
              """, (assessment_type, max_score, assessment_id))
        conn.commit()

        if cursor.rowcount == 0:
            return False

        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def delete_assessment(assessment_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        DELETE FROM assessments
        WHERE assessment_id = ?
        """, (assessment_id,))
        conn.commit()

        if cursor.rowcount == 0:
            return False

        return True

    finally:
                 conn.close()
=======
import sqlite3
from Backend.database import get_connection


def add_assessment(course_id, assessment_type, max_score):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
              INSERT INTO assessments
              (course_id, assessment_type, max_score)
              VALUES (?, ?, ?)
            """, (course_id, assessment_type, max_score))

        conn.commit()

        assessment_id = cursor.lastrowid

        return assessment_id

    except sqlite3.IntegrityError:
        return None

    finally:
        conn.close()


def get_assessments_by_course(course_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""SELECT * FROM assessments
              WHERE course_id = ?
             """, (course_id,))

        result = cursor.fetchall()
        return result

    finally:
        conn.close()


def update_assessment(assessment_id, assessment_type, max_score):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
               UPDATE assessments
               SET assessment_type = ?, max_score = ?
               WHERE assessment_id = ?
              """, (assessment_type, max_score, assessment_id))
        conn.commit()

        if cursor.rowcount == 0:
            return False

        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def delete_assessment(assessment_id):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        DELETE FROM assessments
        WHERE assessment_id = ?
        """, (assessment_id,))
        conn.commit()

        if cursor.rowcount == 0:
            return False

        return True

    finally:
                 conn.close()
 main
