
import os
import sqlite3
import streamlit as st

from datetime import date
from pathlib import Path
from contextlib import closing
from uuid import uuid4
from dotenv import load_dotenv


load_dotenv()

DB_NAME = (
    Path(__file__).resolve().parent.parent
    / "applications.db"
)

# Default to safer session storage
CLOUD_MODE = (
    os.getenv("APP_MODE", "cloud").lower() != "local"
)


def get_session_applications():

    if "tracker_applications" not in st.session_state:

        st.session_state["tracker_applications"] = []

    return st.session_state["tracker_applications"]


def get_connection():

    return sqlite3.connect(DB_NAME)


def initialize_database():

    if CLOUD_MODE:
        return

    with closing(get_connection()) as conn:

        conn.execute("""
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


def add_application(
    company,
    job_title,
    location,
    apply_url,
    status="Saved"
):

    applied_date = (
        str(date.today())
        if status == "Applied"
        else None
    )

    if CLOUD_MODE:

        applications = get_session_applications()

        if any(
            a["apply_url"] == apply_url
            for a in applications
        ):
            return False

        applications.insert(0, {
            "id": uuid4().hex,
            "company": company,
            "job_title": job_title,
            "location": location,
            "apply_url": apply_url,
            "status": status,
            "applied_date": applied_date,
            "notes": ""
        })

        return True

    with closing(get_connection()) as conn:

        cursor = conn.execute("""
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


def get_applications():

    if CLOUD_MODE:

        return get_session_applications()

    with closing(get_connection()) as conn:

        conn.row_factory = sqlite3.Row

        cursor = conn.execute("""
            SELECT * FROM applications
            ORDER BY id DESC
        """)

        return [
            dict(row)
            for row in cursor.fetchall()
        ]


def update_application(
    application_id,
    status,
    notes=""
):

    if CLOUD_MODE:

        for application in get_session_applications():

            if application["id"] == application_id:

                application["status"] = status
                application["notes"] = notes

                if (
                    status == "Applied"
                    and not application["applied_date"]
                ):

                    application["applied_date"] = str(
                        date.today()
                    )

                break

        return

    with closing(get_connection()) as conn:

        conn.execute("""
            UPDATE applications
            SET status = ?,
                notes = ?,
                applied_date = CASE
                    WHEN ? = 'Applied'
                    AND applied_date IS NULL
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


def delete_application(application_id):

    if CLOUD_MODE:

        st.session_state["tracker_applications"] = [
            a for a in get_session_applications()
            if a["id"] != application_id
        ]

        return

    with closing(get_connection()) as conn:

        conn.execute("""
            DELETE FROM applications
            WHERE id = ?
        """, (application_id,))

        conn.commit()


initialize_database()
