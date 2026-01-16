from datetime import datetime
from db import get_connection
from utils import get_current_session


def log_session(
    difficulty: str = "just right",
    words: list[dict] = None
) -> dict:
    """
    Complete a session by logging difficulty and user-used words.

    Args:
        difficulty: User's difficulty rating ("too easy", "too hard", "just right")
        words: List of words used by the user, each with 'french' and 'english' keys

    Returns:
        Confirmation of logged data
    """
    session_id = get_current_session()
    if not session_id:
        return {'success': False, 'error': 'No active session found'}

    conn = get_connection()
    cursor = conn.cursor()

    # Update session with difficulty and completion time
    cursor.execute('''
        UPDATE sessions
        SET difficulty = ?, completed_at = ?
        WHERE session_id = ?
    ''', (difficulty, datetime.now().isoformat(), session_id))

    words_logged = 0
    if words:
        for word in words:
            french = word.get('french', '').strip()
            english = word.get('english', '').strip()

            if not french:
                continue

            # Insert into word_uses (skip if already logged this session)
            cursor.execute('''
                INSERT INTO word_uses (session_id, word_french, meaning_english)
                SELECT ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM word_uses
                    WHERE session_id = ? AND word_french = ?
                )
            ''', (session_id, french, english, session_id, french))

            if cursor.rowcount > 0:
                words_logged += 1

    conn.commit()
    conn.close()

    return {
        'success': True,
        'session_id': session_id,
        'difficulty': difficulty,
        'words_logged': words_logged,
    }


def main():
    import json
    import os

    difficulty = os.environ.get('DIFFICULTY', 'just right')
    words = json.loads(os.environ.get('WORDS', '[]'))

    result = log_session(
        difficulty=difficulty,
        words=words
    )
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
