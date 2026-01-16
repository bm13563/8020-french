import db


def get_trajectory_data() -> dict:
    """
    Get data needed to plan the next scenario in the trajectory.
    Returns:
    - Last 10 completed sessions with their scenarios and concepts
    - Next 10 planned scenarios (those without completed sessions)
    - Core vocabulary for continuity
    """
    conn = db.get_connection()
    cursor = conn.cursor()

    # Get last 10 completed sessions with their scenarios
    cursor.execute('''
        SELECT
            s.session_id,
            s.difficulty,
            sc.scenario_english
        FROM sessions s
        JOIN scenarios sc ON s.scenario_id = sc.scenario_id
        WHERE s.completed_at IS NOT NULL
        ORDER BY s.completed_at DESC
        LIMIT 10
    ''')
    recent_sessions = [
        {"session_id": r[0], "difficulty": r[1], "scenario": r[2]}
        for r in cursor.fetchall()
    ]

    # Get next 10 planned scenarios (no completed session attached)
    # These are scenarios that either have no session or an incomplete session
    cursor.execute('''
        SELECT
            sc.scenario_id,
            sc.scenario_english
        FROM scenarios sc
        LEFT JOIN sessions s ON sc.scenario_id = s.scenario_id AND s.completed_at IS NOT NULL
        WHERE s.session_id IS NULL
        ORDER BY sc.scenario_id
        LIMIT 10
    ''')
    upcoming_scenarios = [
        {"scenario_id": r[0], "scenario": r[1]}
        for r in cursor.fetchall()
    ]

    # Get total scenario count to know the next position
    cursor.execute('SELECT MAX(scenario_id) FROM scenarios')
    max_id = cursor.fetchone()[0] or 0

    # Get core vocabulary for reference
    cursor.execute('SELECT word_french FROM core_dictionary LIMIT 50')
    core_words = [r[0] for r in cursor.fetchall()]

    # Get ALL existing scenarios to avoid repetition
    cursor.execute('SELECT scenario_english FROM scenarios ORDER BY scenario_id')
    all_scenarios = [r[0] for r in cursor.fetchall()]

    conn.close()

    return {
        "recent_sessions": recent_sessions,
        "upcoming_scenarios": upcoming_scenarios,
        "all_existing_scenarios": all_scenarios,
        "next_scenario_position": max_id + 1,
        "core_words_sample": core_words
    }
