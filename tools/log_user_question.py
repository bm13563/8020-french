from db import get_connection
from utils import get_current_session


def log_user_question(user_question: str, agent_answer: str) -> dict:
    """Log a #ask interaction where the user asked a question during a lesson."""
    session_id = get_current_session()
    if not session_id:
        return {"error": "No active session"}

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO user_questions (session_id, user_question, agent_answer)
        VALUES (?, ?, ?)
    ''', (session_id, user_question, agent_answer))

    conn.commit()
    conn.close()

    return {
        "logged": True,
        "session_id": session_id
    }
