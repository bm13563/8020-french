from db import get_connection
from utils import get_current_session


def get_session_answers() -> dict:
    """Fetch all answers from the current (incomplete) session for word extraction."""
    session_id = get_current_session()
    if not session_id:
        return {'session_id': None, 'answers': []}

    conn = get_connection()
    cursor = conn.cursor()

    # Fetch all answers for this session
    cursor.execute('''
        SELECT question_french, answer_french
        FROM scenes
        WHERE session_id = ?
        ORDER BY scene_id
    ''', (session_id,))

    answers = [
        {'question': row[0], 'answer': row[1]}
        for row in cursor.fetchall()
    ]

    conn.close()

    return {
        'session_id': session_id,
        'answers': answers,
    }
