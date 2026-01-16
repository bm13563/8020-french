from db import get_connection


def get_user_questions() -> str:
    """Get user questions from recent sessions for the user profile update."""
    conn = get_connection()
    cursor = conn.cursor()

    # Get questions from last 10 sessions
    cursor.execute('''
        SELECT s.session_id, uq.user_question, uq.agent_answer
        FROM user_questions uq
        JOIN sessions s ON uq.session_id = s.session_id
        ORDER BY uq.created_at DESC
        LIMIT 20
    ''')

    questions = cursor.fetchall()
    conn.close()

    if not questions:
        return ""

    lines = ["## Recent User Questions (#ask interactions)"]
    lines.append("These are questions the user asked during lessons - they indicate areas of curiosity or confusion:\n")

    for session_id, question, answer in questions:
        lines.append(f"- **Q:** {question}")
        lines.append(f"  **A:** {answer}\n")

    return "\n".join(lines)
