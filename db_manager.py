# db_manager.py
import sqlite3
from config import DB_PATH

class ThreadTracker:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.create_table()

    def create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS threads (
                thread_id TEXT PRIMARY KEY,
                scores TEXT
            )
        """)

    def update_thread(self, thread_id: str, score: float) -> float:
        cursor = self.conn.cursor()
        cursor.execute("SELECT scores FROM threads WHERE thread_id = ?", (thread_id,))
        row = cursor.fetchone()
        if row:
            scores = [float(s) for s in row[0].split(",")]
            scores.append(score)
        else:
            scores = [score]

        avg_score = sum(scores)/len(scores)
        scores_str = ",".join(map(str, scores))
        cursor.execute("REPLACE INTO threads (thread_id, scores) VALUES (?, ?)", (thread_id, scores_str))
        self.conn.commit()
        return avg_score
