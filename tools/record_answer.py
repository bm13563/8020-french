from db import get_connection
from utils import get_current_session


def record_answer(question_french: str, answer_french: str, correct: bool, notes: str = None) -> dict:
    """Record a user's answer to a scene question."""
    session_id = get_current_session()
    if not session_id:
        return {"error": "No active session"}

    conn = get_connection()
    cursor = conn.cursor()

    # Truncate notes if too long
    if notes and len(notes) > 100:
        notes = notes[:100]

    cursor.execute('''
        INSERT INTO scenes (session_id, question_french, answer_french, answer_correct, answer_notes)
        VALUES (?, ?, ?, ?, ?)
    ''', (session_id, question_french, answer_french, 1 if correct else 0, notes))

    conn.commit()
    conn.close()

    return {
        "recorded": True,
        "session_id": session_id,
        "correct": correct
    }
