import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).resolve().parent.parent / "thinkbridge.db"

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS challenges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, prompt TEXT NOT NULL, skill TEXT NOT NULL,
            criteria TEXT NOT NULL, created_at TEXT NOT NULL
        )""")
        con.execute("""CREATE TABLE IF NOT EXISTS responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            challenge_id INTEGER NOT NULL, learner TEXT NOT NULL,
            answer TEXT NOT NULL, score INTEGER NOT NULL, feedback TEXT NOT NULL,
            suggestion TEXT NOT NULL, created_at TEXT NOT NULL,
            FOREIGN KEY(challenge_id) REFERENCES challenges(id)
        )""")

def create_challenge(title, prompt, skill, criteria):
    with connect() as con:
        con.execute("INSERT INTO challenges(title,prompt,skill,criteria,created_at) VALUES(?,?,?,?,?)",
                    (title, prompt, skill, criteria, datetime.now().strftime("%Y-%m-%d %H:%M")))

def get_challenges():
    with connect() as con:
        rows = con.execute("SELECT * FROM challenges ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]

def submit_response(challenge_id, learner, answer, result):
    with connect() as con:
        con.execute("""INSERT INTO responses
            (challenge_id,learner,answer,score,feedback,suggestion,created_at)
            VALUES(?,?,?,?,?,?,?)""",
            (challenge_id, learner, answer, result["score"], result["feedback"],
             result["suggestion"], datetime.now().strftime("%Y-%m-%d %H:%M")))

def get_responses(challenge_id=None):
    with connect() as con:
        if challenge_id is None:
            rows = con.execute("""SELECT r.*, c.title FROM responses r
                JOIN challenges c ON c.id=r.challenge_id ORDER BY r.id DESC""").fetchall()
        else:
            rows = con.execute("""SELECT r.*, c.title FROM responses r
                JOIN challenges c ON c.id=r.challenge_id WHERE r.challenge_id=?
                ORDER BY r.id DESC""", (challenge_id,)).fetchall()
        return [dict(r) for r in rows]

def get_stats():
    with connect() as con:
        challenges = con.execute("SELECT COUNT(*) FROM challenges").fetchone()[0]
        submissions = con.execute("SELECT COUNT(*) FROM responses").fetchone()[0]
        avg = con.execute("SELECT AVG(score) FROM responses").fetchone()[0]
        return {"challenges": challenges, "submissions": submissions, "average": round(avg or 0)}
