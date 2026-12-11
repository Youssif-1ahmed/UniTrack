-- Student Management System - SQLite schema (from the Updated ERD)
-- لازم يتنفذ مع كل اتصال: PRAGMA foreign_keys = ON;

PRAGMA foreign_keys = ON;

-- ───────────── USERS ─────────────
CREATE TABLE IF NOT EXISTS users (
    user_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);

-- ───────────── STUDENTS ─────────────
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,                 -- ST001, ST002, ...
    first_name TEXT NOT NULL,
    last_name  TEXT NOT NULL,
    gender     TEXT NOT NULL CHECK (gender IN ('Male', 'Female')),
    mobile     TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (date('now'))  -- مضاف: للـ Dashboard (This Month + الرسم البياني)
);

-- ───────────── COURSES ─────────────
CREATE TABLE IF NOT EXISTS courses (
    course_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    course_code TEXT NOT NULL UNIQUE,
    course_name TEXT NOT NULL
);

-- ───────────── ENROLLMENTS ─────────────
CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id    TEXT    NOT NULL,
    course_id     INTEGER NOT NULL,
    UNIQUE (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (course_id)  REFERENCES courses(course_id)   ON DELETE CASCADE
);

-- ───────────── ASSESSMENTS ─────────────
CREATE TABLE IF NOT EXISTS assessments (
    assessment_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id       INTEGER NOT NULL,
    assessment_type TEXT    NOT NULL,            -- Midterm, Final, Quiz ...
    max_score       REAL    NOT NULL CHECK (max_score > 0),
    UNIQUE (course_id, assessment_type),
    FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE
);

-- ───────────── GRADES ─────────────
CREATE TABLE IF NOT EXISTS grades (
    grade_id      INTEGER PRIMARY KEY AUTOINCREMENT,
    enrollment_id INTEGER NOT NULL,
    assessment_id INTEGER NOT NULL,
    course_id     INTEGER NOT NULL,              -- موجود في الـ ERD (مكرر، ممكن تشيله)
    score         REAL    NOT NULL CHECK (score >= 0),  -- مضاف: الـ ERD ناقصه
    UNIQUE (enrollment_id, assessment_id),
    FOREIGN KEY (enrollment_id) REFERENCES enrollments(enrollment_id) ON DELETE CASCADE,
    FOREIGN KEY (assessment_id) REFERENCES assessments(assessment_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id)     REFERENCES courses(course_id)         ON DELETE CASCADE
);

-- ───────────── INDEXES (لتسريع البحث والـ JOIN) ─────────────
CREATE INDEX IF NOT EXISTS idx_students_name   ON students(first_name, last_name);
CREATE INDEX IF NOT EXISTS idx_enroll_student  ON enrollments(student_id);
CREATE INDEX IF NOT EXISTS idx_enroll_course   ON enrollments(course_id);
CREATE INDEX IF NOT EXISTS idx_assess_course   ON assessments(course_id);
CREATE INDEX IF NOT EXISTS idx_grades_enroll   ON grades(enrollment_id);
