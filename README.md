# UniTrack

A desktop student management system for a university department, built in Python with a CustomTkinter interface and a local SQLite database. It keeps student records, courses, enrollments, assessments and grades, shows live counts on a dashboard, and has a built-in AI assistant that answers questions about the data.

The AI runs entirely on your own machine through [Ollama](https://ollama.com). No data leaves the computer.

## Features

- **Accounts** - sign up and log in. Passwords are stored as PBKDF2-HMAC-SHA256 hashes with a random 16-byte salt per user and 200,000 iterations, and compared in constant time.
- **Students** - register a student with first name, last name, gender and mobile number. IDs are generated automatically (`ST001`, `ST002`, ...). Validation runs before anything is written to the database. Search, update and delete are supported.
- **Courses, enrollments, assessments and grades** - full add/update/delete for courses and assessments, enroll and unenroll students, and store scores against each assessment.
- **Dashboard** - total students, male and female counts, students added this month, and total courses, read live from the database.
- **AI assistant** - a chat page that sends your question to a local Ollama model. Before each request the app reads the database (student counts, gender split, student list, course list and all recorded grades) and puts it in the system prompt, so the assistant answers from the real records and says when something is missing instead of guessing. It replies in whatever language you write in. The page also has a chart and a prediction list, which are static placeholders and not computed from your data.
- **Windows executable** - `UniTrack.spec` builds a single `.exe` with PyInstaller, icon included.

## Stack

- Python 3
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for the UI, Tkinter underneath
- Pillow for image handling
- SQLite through the standard `sqlite3` module
- Ollama over its local HTTP API (`/api/chat`, `/api/tags`), called with `urllib`
- PyInstaller for packaging

## Project layout

```
Final_Unitrack/
├── main.py                 # app entry point and page navigation
├── ai_ollama.py            # Ollama client + system prompt with database context
├── import_students.py      # one-off script: import students from an Excel sheet
├── UniTrack.spec           # PyInstaller build spec
├── unitrack.ico            # app icon
├── Backend/
│   ├── database.py         # connection helper and init_db()
│   ├── schema.sql          # tables, foreign keys and indexes
│   ├── login.py            # password verification and session user
│   ├── signup.py           # password hashing and account creation
│   ├── students.py         # student CRUD and validation
│   ├── courses.py
│   ├── enrollments.py
│   ├── assessments.py
│   ├── dashboard.py        # aggregate queries for the dashboard
│   └── ai_database.py      # builds the database context sent to the model
├── ui/                     # one module per screen
└── assets/                 # icons and images
```

## Setup

Python 3.9 or newer.

```bash
git clone https://github.com/Youssif-1ahmed/UniTrack.git
cd UniTrack
pip install -r requirements.txt
```

## Run

```bash
cd Final_Unitrack
python main.py
```

The database is created on first launch at `Final_Unitrack/Backend/student_management.db`, using `Backend/schema.sql`. It is not in the repository, and it should not be committed - it holds user accounts.

Create an account on the sign-up screen, then log in.

## AI assistant setup

The AI page needs Ollama running locally. The app talks to it at `http://localhost:11434` and uses the model `llama3.2:3b` by default.

1. Install Ollama from [ollama.com](https://ollama.com/download).
2. Pull the model:

   ```bash
   ollama pull llama3.2:3b
   ```

3. Start the Ollama server if it is not already running:

   ```bash
   ollama serve
   ```

4. Open the AI page in UniTrack and ask a question.

To use a different model, change the default in `Ollama.__init__` in `Final_Unitrack/ai_ollama.py`:

```python
def __init__(self, model="llama3.2:3b"):
```

If Ollama is not running, the chat returns "Cannot connect to Ollama. Check if the server is running." instead of failing silently.

What the model sees before each answer is built in `Backend/ai_database.py`: total students, total courses, total enrollments, the gender split, the first 30 students by name, every course name, and every grade joined to its student, course and assessment. Adjust that function if you want to send more or less context.

## Build a Windows executable

```bash
cd Final_Unitrack
pip install pyinstaller
pyinstaller UniTrack.spec
```

The executable lands in `dist/`.

`UniTrack.spec` bundles `Backend/schema.sql` and, if the file exists at build time, `Backend/student_management.db`. When the app runs as a frozen exe, `Backend/database.py` copies that bundled database to `%LOCALAPPDATA%\UniTrack\student_management.db` the first time it starts. A build made from a clean checkout has no `.db` file to bundle, and that copy step then fails on first launch. Two ways around it: build from a folder that already has a database, or remove the `.db` line from `datas` in `UniTrack.spec` and make the copy in `database.py` conditional on the source file existing - `init_db()` will then create an empty database from `schema.sql`.

## Import students from Excel

`import_students.py` reads `UniTrack_Demo_Students_100.xlsx` from the working directory, validates every row, and inserts all 100 students in one transaction. It needs `pandas` and expects the sheet to have `first_name`, `last_name`, `gender` and `mobile` columns. It is a one-off utility, not part of the app.

## Notes

- Interface labels are in English. Code comments and `schema.sql` are a mix of English and Arabic.
- There are no tests yet.
- Built as a university team project.
