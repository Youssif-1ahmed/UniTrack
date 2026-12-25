import pandas as pd

from Backend.database import get_connection
from Backend.students import validate_student

# Read Excel data
df = pd.read_excel("UniTrack_Demo_Students_100.xlsx", dtype=str).fillna("")

students = []

# Validate all students before changing the database
for _, row in df.iterrows():

    first = row["first_name"].strip()
    last = row["last_name"].strip()
    gender = row["gender"].strip()
    mobile = row["mobile"].strip()

    is_valid, message = validate_student(first, last, gender, mobile)

    if not is_valid:
        raise ValueError(f"Invalid student: {first} {last} - {message}")

    students.append((first, last, gender, mobile))

if len(students) != 100:
    raise ValueError(f"Expected 100 students, found {len(students)}")


# Import using one transaction
conn = get_connection()

try:
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students")

    for first, last, gender, mobile in students:

        cursor.execute(
            """
            INSERT INTO students
            (student_id, first_name, last_name, gender, mobile)
            VALUES (?, ?, ?, ?, ?)
        """,
            (
                f"ST{cursor.execute('SELECT COUNT(*) FROM students').fetchone()[0] + 1:03d}",
                first,
                last,
                gender,
                mobile,
            ),
        )

    conn.commit()

    print("Import completed successfully!")
    print("Total students:", len(students))
    print("First ID: ST001")
    print("Last ID: ST100")

except Exception:
    conn.rollback()
    raise

finally:
    conn.close()
