from db import get_connection
from utils import get_current_session


def review_words(
    approved: bool,
    violations: list[str] = None,
    feedback: str = None
) -> dict:
    """
    Review the vocabulary selection for 8020 compliance.

    Args:
        approved: True if the vocabulary passes review, False if it needs revision
        violations: List of specific violations found (if not approved)
        feedback: Specific feedback for the choose_words step to fix issues

    Returns:
        Review result with routing information
    """
    session_id = get_current_session()

    if approved:
        # Clear any previous feedback
        if session_id:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                'DELETE FROM review_feedback WHERE session_id = ?',
                (session_id,)
            )
            conn.commit()
            conn.close()

        return {
            "approved": True,
            "message": "Vocabulary approved"
        }
    else:
        # Store feedback for the next choose_words iteration
        feedback_text = feedback or "Please revise the vocabulary selection"
        if session_id:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT OR REPLACE INTO review_feedback (session_id, feedback)
                VALUES (?, ?)
            ''', (session_id, feedback_text))
            conn.commit()
            conn.close()

        return {
            "approved": False,
            "violations": violations or [],
            "feedback": feedback_text
        }


def main():
    import json
    import os

    approved = os.environ.get('APPROVED', 'false').lower() == 'true'
    violations = json.loads(os.environ.get('VIOLATIONS', '[]'))
    feedback = os.environ.get('FEEDBACK', '')

    result = review_words(
        approved=approved,
        violations=violations,
        feedback=feedback
    )
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
