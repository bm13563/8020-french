import db


def get_user_profile_summary() -> dict:
    """
    Get the user profile summary for lesson planning.
    Returns just the profile fields, not the detailed performance data.
    """
    conn = db.get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT strengths, weaknesses, notes
        FROM user_profile
        WHERE id = 1
    ''')
    row = cursor.fetchone()

    conn.close()

    if row and any(row):
        return {
            "user_profile": {
                "strengths": row[0] or "",
                "weaknesses": row[1] or "",
                "notes": row[2] or ""
            }
        }
    return {"user_profile": None}
