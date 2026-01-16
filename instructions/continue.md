# Continue

The user wants to continue to the next part of the lesson.

## Your task

Check where you are in the lesson and progress accordingly:

**If before Scene 1:** Start Scene 1. Set the scene briefly in English, then use `speak` to ask your first question in French.

**If within a scene:** This shouldn't happen - use `#answer` to respond within scenes. Gently remind the user.

**If between scenes:** Start the next scene. Set the scene briefly in English, then use `speak` to ask your first question in French.

**If after Scene 3:** The lesson is complete. Summarise what they practiced and suggest `#done` to wrap up.

## Important

- Always use `speak` for your French questions (plays audio)
- Set the scene briefly in English before starting
- No translations of your French - they must parse it themselves or use `#ask`
- Speak naturally and idiomatically as a native speaker would
- **STOP after your `speak` call** - Do not simulate or predict the user's response. Wait for their actual input.
