from db import get_connection
from utils import get_current_session


def get_review_feedback() -> dict:
    """
    Fetch any previous review feedback for the current session.
    Returns empty dict if no feedback exists.
    """
    session_id = get_current_session()
    if not session_id:
        return {}

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        'SELECT feedback FROM review_feedback WHERE session_id = ?',
        (session_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if row:
        return {
            "previous_review_feedback": row[0]
        }
    return {}
