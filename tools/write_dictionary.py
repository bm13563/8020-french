from pathlib import Path
from db import get_connection

LESSONS_DIR = Path(__file__).parent.parent / 'lessons'


def write_dictionary() -> dict:
    """
    Write the full dictionary and core words to markdown files.

    Returns:
        Success status and file paths
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Get full dictionary (all words with use counts)
    cursor.execute('''
        SELECT word_french, meaning_english, uses
        FROM dictionary
        ORDER BY uses DESC, word_french
    ''')
    all_words = cursor.fetchall()

    # Get core words
    cursor.execute('''
        SELECT cd.word_french, d.meaning_english, d.uses
        FROM core_dictionary cd
        LEFT JOIN dictionary d ON cd.word_french = d.word_french
        ORDER BY d.uses DESC, cd.word_french
    ''')
    core_words = cursor.fetchall()

    conn.close()

    # Create lessons directory if it doesn't exist
    LESSONS_DIR.mkdir(exist_ok=True)

    # Write dictionary.md
    dict_lines = ["# French Dictionary", "", "All words encountered, sorted by usage.", ""]
    dict_lines.append("| French | English | Uses |")
    dict_lines.append("|--------|---------|------|")
    for french, english, uses in all_words:
        dict_lines.append(f"| {french} | {english} | {uses} |")

    dict_path = LESSONS_DIR / "dictionary.md"
    dict_path.write_text("\n".join(dict_lines))

    # Write core.md
    core_lines = ["# Core Vocabulary", "", "Words mastered and locked in. Use these consistently.", ""]
    core_lines.append("| French | English | Uses |")
    core_lines.append("|--------|---------|------|")
    for french, english, uses in core_words:
        english = english or "(no definition)"
        uses = uses or 0
        core_lines.append(f"| {french} | {english} | {uses} |")

    core_path = LESSONS_DIR / "core.md"
    core_path.write_text("\n".join(core_lines))

    return {
        "success": True,
        "dictionary_file": str(dict_path),
        "core_file": str(core_path),
        "total_words": len(all_words),
        "core_words": len(core_words)
    }


def main():
    result = write_dictionary()
    print(result)


if __name__ == '__main__':
    main()
