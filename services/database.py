
import sqlite3
from datetime import date
from pathlib import Path
from contextlib import closing


DB_NAME = Path(__file__).resolve().parent.parent / "applications.db"


# Connect to database
def get_connection():

    return sqlite3.connect(DB_NAME)


# Create database table
def initialize_database():

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                job_title TEXT NOT NULL,
                location TEXT,
                apply_url TEXT UNIQUE NOT NULL,
                status TEXT DEFAULT 'Saved',
                applied_date TEXT,
                notes TEXT DEFAULT ''
            )
        """)

        conn.commit()


# Add internship application
def add_application(
    company,
    job_title,
    location,
    apply_url,
    status="Saved"
):

    applied_date = (
        str(date.today()) if status == "Applied" else None
    )

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR IGNORE INTO applications
            (
                company,
                job_title,
                location,
                apply_url,
                status,
                applied_date
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            company,
            job_title,
            location,
            apply_url,
            status,
            applied_date
        ))

        conn.commit()

        return cursor.rowcount == 1


# Retrieve all applications
def get_applications():

    with closing(get_connection()) as conn:

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM applications
            ORDER BY id DESC
        """)

        return [dict(row) for row in cursor.fetchall()]


# Update application status
def update_application(application_id, status, notes=""):

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        cursor.execute("""
            UPDATE applications
            SET status = ?,
                notes = ?,
                applied_date = CASE
                    WHEN ? = 'Applied' AND applied_date IS NULL
                    THEN ?
                    ELSE applied_date
                END
            WHERE id = ?
        """, (
            status,
            notes,
            status,
            str(date.today()),
            application_id
        ))

        conn.commit()


# Delete application
def delete_application(application_id):

    with closing(get_connection()) as conn:

        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM applications
            WHERE id = ?
        """, (application_id,))

        conn.commit()


# Initialize database automatically
initialize_database()
