import db


def plan_next_scenario(scenario_english: str) -> dict:
    """
    Add a new scenario to the trajectory.
    This extends the rolling horizon of planned sessions.
    """
    conn = db.get_connection()
    cursor = conn.cursor()

    cursor.execute(
        'INSERT INTO scenarios (scenario_english) VALUES (?)',
        (scenario_english,)
    )
    scenario_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return {
        "success": True,
        "scenario_id": scenario_id,
        "scenario_english": scenario_english
    }


def main():
    import os
    result = plan_next_scenario(
        scenario_english=os.environ.get('SCENARIO_ENGLISH', '')
    )
    print(result)


if __name__ == '__main__':
    main()
