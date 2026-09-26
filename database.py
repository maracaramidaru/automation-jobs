
import sqlite3
import config
from datetime import datetime

def init_db():
    conn = sqlite3.connect(config.DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS joburi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titlu TEXT,
            companie TEXT,
            locatie TEXT,
            salariu TEXT,
            data_adaugat TEXT
        )
    """)
    conn.commit()
    conn.close()
    print("[DB] Baza de date initializata!")

def job_exists(titlu, companie):
    conn = sqlite3.connect(config.DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id FROM joburi
        WHERE titlu = ? AND companie = ?
    """, (titlu, companie))
    rezultat = cursor.fetchone()
    conn.close()
    return rezultat is not None

def save_job(job):
    if job_exists(job["titlu"], job["companie"]):
        print(f"  [DB] Deja existent: {job['titlu']}")
        return
    conn = sqlite3.connect(config.DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO joburi (titlu, companie, locatie, salariu, data_adaugat)
        VALUES (?, ?, ?, ?, ?)
    """, (
        job["titlu"],
        job["companie"],
        job["locatie"],
        job["salariu"],
        datetime.now().strftime("%Y-%m-%d %H:%M")
    ))
    conn.commit()
    conn.close()
    print(f"  [DB] Salvat: {job['titlu']} la {job['companie']}")

def get_all_jobs():
    conn = sqlite3.connect(config.DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM joburi
        ORDER BY data_adaugat DESC
    """)
    joburi = cursor.fetchall()
    conn.close()
    return joburi