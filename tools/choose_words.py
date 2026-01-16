from db import get_connection
from utils import get_current_session


def choose_words(
    vocabulary: list[dict],
    phrases: list[dict],
    notes: list[str]
) -> dict:
    """
    Record the French vocabulary chosen for a lesson.

    Args:
        vocabulary: List of words with french, english, status, and optional conjugations
        phrases: List of phrases with french, english, scene number, and concepts
        notes: Teaching notes for the tutor

    Returns:
        The lesson vocabulary for the tutor agent
    """
    session_id = get_current_session()

    if session_id:
        conn = get_connection()
        cursor = conn.cursor()

        # Log each vocabulary word to word_uses
        for word in vocabulary:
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

        conn.commit()
        conn.close()

    return {
        "success": True,
        "vocabulary": vocabulary,
        "phrases": phrases,
        "notes": notes,
    }


def main():
    import json
    import os

    vocabulary = json.loads(os.environ.get('VOCABULARY', '[]'))
    phrases = json.loads(os.environ.get('PHRASES', '[]'))
    notes = json.loads(os.environ.get('NOTES', '[]'))

    result = choose_words(
        vocabulary=vocabulary,
        phrases=phrases,
        notes=notes
    )
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
