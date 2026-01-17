import re
from typing import Optional


def read_markdown(file_path: str) -> str:
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def parse_command(prompt: str) -> Optional[dict]:
    """Parse a #command from user prompt. Returns {'command': str, 'args': str|None} or None."""
    match = re.search(r'#(\w+)(?:\s+(.+))?$', prompt.strip())
    if not match:
        return None
    return {
        'command': match.group(1),
        'args': match.group(2)
    }


def get_current_session() -> Optional[int]:
    """Get the current (most recent incomplete) session ID."""
    from db import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT session_id FROM sessions
        WHERE completed_at IS NULL
        ORDER BY session_id DESC LIMIT 1
    ''')
    row = cursor.fetchone()
    conn.close()

    return row[0] if row else None


def get_last_completed_session() -> Optional[int]:
    """Get the most recently completed session ID."""
    from db import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT session_id FROM sessions
        WHERE completed_at IS NOT NULL
        ORDER BY completed_at DESC LIMIT 1
    ''')
    row = cursor.fetchone()
    conn.close()

    return row[0] if row else None
