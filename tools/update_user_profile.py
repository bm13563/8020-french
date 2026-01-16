from datetime import datetime

import db


def update_user_profile(strengths: str, weaknesses: str, notes: str) -> dict:
    """
    Update the rolling user profile with compacted observations.
    Each field should be under ~150 words to keep total under 500.
    """
    conn = db.get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        UPDATE user_profile
        SET strengths = ?,
            weaknesses = ?,
            notes = ?,
            updated_at = ?
        WHERE id = 1
    ''', (strengths, weaknesses, notes, datetime.now().isoformat()))

    conn.commit()
    conn.close()

    return {
        "success": True,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "notes": notes
    }


def main():
    import os
    result = update_user_profile(
        strengths=os.environ.get('STRENGTHS', ''),
        weaknesses=os.environ.get('WEAKNESSES', ''),
        notes=os.environ.get('NOTES', '')
    )
    print(result)


if __name__ == '__main__':
    main()
