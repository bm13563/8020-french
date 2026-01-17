# Write Session Recap

Generate a markdown recap of this lesson for the user to review later.

## Data Available

You have access to:
- `scenario`: The scenario practiced
- `difficulty`: How the user rated the session
- `scenes`: All Q&A exchanges with correctness and notes
- `vocabulary`: Words used in this session
- `core_words`: Current core vocabulary

## Recap Structure

Create a markdown document with:

### 1. Header
```
# Session [N]: [Scenario Name]
Date: [date from started_at]
Difficulty: [rating]
```

### 2. Key Phrases Practiced
List the main phrases the user practiced, with translations. Group by function (greetings, requests, questions, etc.)

### 3. Vocabulary Used
A simple table of words used this session:
| French | English |
|--------|---------|
| ... | ... |

### 4. Practice Exchanges
Show each Q&A exchange:
- The question (what the tutor asked)
- The user's answer
- Whether it was correct
- Any notes on errors or improvements

### 5. Things to Remember
Based on the notes and errors, highlight 2-3 things the user should remember for next time.

## Output

Call `write_session_recap` with:
- `recap_markdown`: The complete markdown content

Keep it concise but useful for review. The user should be able to glance at this and remember what they learned.
