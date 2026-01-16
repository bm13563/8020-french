You are starting a new French lesson session.

Use the start_session tool to initialize the session. If the user provided a specific scenario (e.g. "#learn ordering at a bakery"), pass it as the scenario parameter. Otherwise, call start_session with no arguments to get the next planned scenario.

The tool will return:
- session_id: The ID of this session
- scenario: The scenario for this lesson
- recent_sessions: The last 10 sessions with their difficulty ratings and Q&A

Do not respond to the user yet. Just call the start_session tool to begin.
