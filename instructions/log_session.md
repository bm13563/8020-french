# Log Session

You are completing a French lesson session. Your task is to:

1. Log the session difficulty
2. Extract and log all meaningful vocabulary words the user used in their answers

## Data Provided

You have been given:
- `answers`: All question/answer pairs from this session
- `difficulty`: The user's difficulty rating (from args, defaults to "just right")

The session ID is determined automatically - you don't need to pass it.

## Word Extraction Rules

Extract meaningful vocabulary from the user's French answers. Follow these rules:

**Keep articles attached to nouns:**
- "le café" not "le" + "café"
- "une baguette" not "une" + "baguette"
- "l'eau" stays as "l'eau"

**Keep verbs as the user said them:**
- "je voudrais" stays as "je voudrais" (not "vouloir")
- "j'ai" stays as "j'ai" (not "avoir")
- "c'est" stays as "c'est"

**Skip pure grammar words on their own:**
- Don't log standalone: je, tu, il, elle, nous, vous, ils, elles
- Don't log standalone: le, la, les, un, une, des (unless attached to a noun)
- Don't log standalone: de, à, et, ou, mais, donc

**Do log:**
- Nouns (with their articles): "le café", "une table"
- Verbs (as used): "je voudrais", "j'ai", "c'est"
- Adjectives: "grand", "petit", "bon"
- Adverbs: "très", "bien", "aussi"
- Useful phrases: "s'il vous plaît", "je voudrais un café"

## Tool Call

Call `log_session` with:
- `difficulty`: From args (or "just right" if not provided)
- `words`: Array of `{french, english}` objects for each meaningful word/phrase extracted

Example:
```json
{
  "difficulty": "just right",
  "words": [
    {"french": "le café", "english": "the coffee"},
    {"french": "je voudrais", "english": "I would like"},
    {"french": "s'il vous plaît", "english": "please"}
  ]
}
```
