from db import get_connection


def get_word_data() -> dict:
    """Fetch core and non-core vocabulary data."""
    conn = get_connection()
    cursor = conn.cursor()

    # Core words
    cursor.execute('''
        SELECT d.word_french, d.meaning_english
        FROM core_dictionary cd
        JOIN dictionary d ON cd.word_french = d.word_french
    ''')
    core_words = [{'french': row[0], 'english': row[1]} for row in cursor.fetchall()]

    # Non-core words with use counts
    cursor.execute('''
        SELECT d.word_french, d.meaning_english, d.uses
        FROM dictionary d
        LEFT JOIN core_dictionary cd ON d.word_french = cd.word_french
        WHERE cd.word_french IS NULL
        ORDER BY d.uses DESC
    ''')
    non_core_words = [
        {'french': row[0], 'english': row[1], 'uses': row[2]}
        for row in cursor.fetchall()
    ]

    conn.close()

    return {
        'core_words': core_words,
        'non_core_words': non_core_words,
    }
