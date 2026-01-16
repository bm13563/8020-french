import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / 'french.db'

def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scenarios (
            scenario_id INTEGER PRIMARY KEY AUTOINCREMENT,
            scenario_english TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sessions (
            session_id INTEGER PRIMARY KEY AUTOINCREMENT,
            scenario_id INTEGER,
            difficulty TEXT,
            started_at TEXT,
            completed_at TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scenes (
            scene_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER,
            question_french TEXT,
            answer_french TEXT,
            answer_correct INTEGER,
            answer_notes TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS word_uses (
            word_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER,
            word_french TEXT,
            meaning_english TEXT
        )
    ''')

    cursor.execute('DROP VIEW IF EXISTS dictionary')
    cursor.execute('''
        CREATE VIEW dictionary AS
        SELECT
            word_french,
            MAX(meaning_english) as meaning_english,
            COUNT(*) as uses
        FROM word_uses
        GROUP BY word_french
        ORDER BY uses DESC
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS core_dictionary (
            word_french TEXT PRIMARY KEY
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_profile (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            strengths TEXT,
            weaknesses TEXT,
            notes TEXT,
            updated_at TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER,
            user_question TEXT,
            agent_answer TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS review_feedback (
            session_id INTEGER PRIMARY KEY,
            feedback TEXT
        )
    ''')

    cursor.execute('''
        INSERT OR IGNORE INTO user_profile (id, strengths, weaknesses, notes)
        VALUES (1, '', '', '')
    ''')

    conn.commit()
    conn.close()


def main():
    init_db()
    print('Database initialized')


if __name__ == '__main__':
    main()
