import os
from datetime import datetime
from typing import Optional

from db import get_connection, init_db


def start_session(scenario: Optional[str] = None) -> dict:
    init_db()
    conn = get_connection()
    cursor = conn.cursor()

    scenario_id = None
    scenario_english = scenario

    if scenario:
        cursor.execute('INSERT INTO scenarios (scenario_english) VALUES (?)', (scenario,))
        scenario_id = cursor.lastrowid
    else:
        cursor.execute('''
            SELECT s.scenario_id, s.scenario_english
            FROM scenarios s
            LEFT JOIN sessions ss ON s.scenario_id = ss.scenario_id
            WHERE ss.session_id IS NULL
            ORDER BY s.scenario_id
            LIMIT 1
        ''')
        row = cursor.fetchone()
        if row:
            scenario_id, scenario_english = row

    cursor.execute(
        'INSERT INTO sessions (scenario_id, started_at) VALUES (?, ?)',
        (scenario_id, datetime.now().isoformat())
    )
    session_id = cursor.lastrowid

    conn.commit()

    # recent sessions with difficulty and scenes
    cursor.execute('''
        SELECT session_id, difficulty
        FROM sessions
        WHERE session_id != ?
        ORDER BY session_id DESC
        LIMIT 10
    ''', (session_id,))
    sessions_rows = cursor.fetchall()

    recent_sessions = []
    for sess_id, difficulty in sessions_rows:
        cursor.execute('''
            SELECT question_french, answer_french
            FROM scenes
            WHERE session_id = ?
            ORDER BY scene_id
        ''', (sess_id,))
        scenes = [{'question': row[0], 'answer': row[1]} for row in cursor.fetchall()]
        recent_sessions.append({
            'session_id': sess_id,
            'difficulty': difficulty,
            'scenes': scenes
        })

    conn.close()

    return {
        'success': True,
        'session_id': session_id,
        'scenario_id': scenario_id,
        'scenario': scenario_english,
        'recent_sessions': recent_sessions,
    }


def main():
    scenario = os.environ.get('SCENARIO')
    result = start_session(scenario)
    print(result)


if __name__ == '__main__':
    main()
