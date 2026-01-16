from db import get_connection


def promote_to_core(words: list[str]) -> dict:
    """
    Promote words to core status.

    Args:
        words: List of French words/phrases to promote to core

    Returns:
        Confirmation of promoted words
    """
    if not words:
        return {'success': True, 'promoted': []}

    conn = get_connection()
    cursor = conn.cursor()

    promoted = []
    for french in words:
        french = french.strip()
        if not french:
            continue

        # Check word exists in dictionary
        cursor.execute('''
            SELECT 1 FROM dictionary WHERE word_french = ?
        ''', (french,))
        if not cursor.fetchone():
            continue

        # Check if already core
        cursor.execute('''
            SELECT 1 FROM core_dictionary WHERE word_french = ?
        ''', (french,))
        if cursor.fetchone():
            continue  # Already core

        # Promote to core
        cursor.execute('''
            INSERT INTO core_dictionary (word_french) VALUES (?)
        ''', (french,))
        promoted.append(french)

    conn.commit()
    conn.close()

    return {
        'success': True,
        'promoted': promoted,
    }


def main():
    import json
    import os

    words = json.loads(os.environ.get('WORDS', '[]'))
    result = promote_to_core(words=words)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
