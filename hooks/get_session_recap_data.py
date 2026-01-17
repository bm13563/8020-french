from db import get_connection
from utils import get_current_session, get_last_completed_session


def get_session_recap_data() -> dict:
    """Get all data needed to generate a session recap."""
    # Try current (incomplete) session first, fall back to last completed
    session_id = get_current_session() or get_last_completed_session()
    if not session_id:
        return {'session_id': None}

    conn = get_connection()
    cursor = conn.cursor()

    # Get session info with scenario
    cursor.execute('''
        SELECT s.session_id, s.difficulty, s.started_at, sc.scenario_english
        FROM sessions s
        JOIN scenarios sc ON s.scenario_id = sc.scenario_id
        WHERE s.session_id = ?
    ''', (session_id,))
    session_row = cursor.fetchone()

    # Get all Q&A for this session
    cursor.execute('''
        SELECT question_french, answer_french, answer_correct, answer_notes
        FROM scenes
        WHERE session_id = ?
        ORDER BY scene_id
    ''', (session_id,))
    scenes = [
        {
            'question': row[0],
            'answer': row[1],
            'correct': bool(row[2]),
            'notes': row[3]
        }
        for row in cursor.fetchall()
    ]

    # Get vocabulary used this session
    cursor.execute('''
        SELECT word_french, meaning_english
        FROM word_uses
        WHERE session_id = ?
        ORDER BY word_french
    ''', (session_id,))
    vocabulary = [
        {'french': row[0], 'english': row[1]}
        for row in cursor.fetchall()
    ]

    # Get core words for reference
    cursor.execute('SELECT word_french FROM core_dictionary ORDER BY word_french')
    core_words = [row[0] for row in cursor.fetchall()]

    conn.close()

    return {
        'session_id': session_id,
        'scenario': session_row[3] if session_row else None,
        'difficulty': session_row[1] if session_row else None,
        'started_at': session_row[2] if session_row else None,
        'scenes': scenes,
        'vocabulary': vocabulary,
        'core_words': core_words
    }
