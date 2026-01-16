# Review Vocabulary

Review the user's vocabulary and decide which words should be promoted to **core** status.

## What is a Core Word?

A core word is the **8020 word for a concept** - the single, versatile word we want the user to always use instead of synonyms or alternatives.

When a word is core:
- The tutor will redirect users away from synonyms toward the core word
- It becomes part of the user's permanent, reusable toolkit
- No alternatives should be introduced for the same function

## Data Provided

You have:
- `non_core_words`: All words not yet core, with their use counts
- `core_words`: Current core vocabulary
- Previous step output with words from the just-completed session

## Criteria for Core Status

A word should become core if:

1. **It's the 8020 way to express a function** - The simplest, most versatile option
2. **Has alternatives to block** - Synonyms OR functionally equivalent phrases we want to redirect
3. **No alternative is already core** - Never promote if a core word already covers that function

### Examples

- "je voudrais" - blocks "je veux", "je prends", "donnez-moi", etc.
- "vous avez...?" - blocks "avez-vous...?", "est-ce que vous avez...?", "il y a...?"
- "un café" - blocks "un expresso", "un crème", "un allongé", etc.
- "c'est combien?" - blocks "ça fait combien?", "quel est le prix?"

## Rules

1. **Never promote synonyms of existing core words.** If "je voudrais" is core, don't promote "je veux".
2. **Be selective.** Not every word needs to be core. Use your judgment.
3. **Core status is permanent.** Only promote words you're confident about.

## Tool Call

Call `promote_to_core` with a list of French words to promote:

```json
{
  "words": ["je voudrais", "un café"]
}
```

If no words should be promoted this session, call with an empty list:

```json
{
  "words": []
}
```
