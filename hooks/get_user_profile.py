import db


def get_user_profile() -> dict:
    """
    Get the current user profile for review/update.
    Also fetches recent session performance to inform the update.
    """
    conn = db.get_connection()
    cursor = conn.cursor()

    # Get current profile
    cursor.execute('''
        SELECT strengths, weaknesses, notes, updated_at
        FROM user_profile
        WHERE id = 1
    ''')
    row = cursor.fetchone()
    current_profile = {
        "strengths": row[0] or "",
        "weaknesses": row[1] or "",
        "notes": row[2] or "",
        "last_updated": row[3]
    }

    # Get recent session performance (last 5 sessions)
    cursor.execute('''
        SELECT
            s.session_id,
            s.difficulty,
            sc.scenario_english,
            (SELECT COUNT(*) FROM scenes WHERE session_id = s.session_id AND answer_correct = 1) as correct,
            (SELECT COUNT(*) FROM scenes WHERE session_id = s.session_id AND answer_correct = 0) as incorrect
        FROM sessions s
        JOIN scenarios sc ON s.scenario_id = sc.scenario_id
        WHERE s.completed_at IS NOT NULL
        ORDER BY s.completed_at DESC
        LIMIT 5
    ''')
    recent_performance = [
        {
            "session_id": r[0],
            "difficulty": r[1],
            "scenario": r[2],
            "correct": r[3],
            "incorrect": r[4]
        }
        for r in cursor.fetchall()
    ]

    # Get recent answer notes (mistakes/feedback from last 3 sessions)
    cursor.execute('''
        SELECT sc.question_french, sc.answer_french, sc.answer_notes
        FROM scenes sc
        JOIN sessions s ON sc.session_id = s.session_id
        WHERE s.completed_at IS NOT NULL
        AND sc.answer_notes IS NOT NULL
        AND sc.answer_notes != ''
        ORDER BY s.completed_at DESC
        LIMIT 15
    ''')
    recent_feedback = [
        {"question": r[0], "answer": r[1], "notes": r[2]}
        for r in cursor.fetchall()
    ]

    conn.close()

    return {
        "current_profile": current_profile,
        "recent_performance": recent_performance,
        "recent_feedback": recent_feedback
    }
