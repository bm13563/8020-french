Translate the English lesson plan into French vocabulary. Your job is to select the exact French words and phrases the user will learn and practice in this lesson.

## Review Feedback

If there is `previous_review_feedback` in your data, your previous vocabulary selection was REJECTED. You MUST address the feedback before resubmitting. Read the feedback carefully and fix the specific issues mentioned.

## Your Goal

Choose the **absolute minimum** set of French words needed to complete the three scenes.

The 8020 philosophy: **one word, many situations**. If a word can handle a job, never introduce another word for the same job. The user builds a small, powerful vocabulary they use everywhere - not a large vocabulary with "the right word for each situation."

## The Core Question

Before adding ANY new word, ask: **"Can a word the user already knows handle this situation?"**

This isn't just about avoiding synonyms in one lesson - it's about looking at the user's ENTIRE vocabulary history and finding creative ways to reuse what they've learned.

### Examples of Stretching Existing Words

If the user already knows "je voudrais" (I would like):
- Don't add "je prends" for ordering → "je voudrais" works fine
- Don't add "je veux" → "je voudrais" is more polite and versatile
- Don't add "pouvez-vous" for requests → "je voudrais" + noun handles most requests

If the user already knows "vous avez" (do you have):
- Don't add "est-ce qu'il y a" → "vous avez...?" works
- Don't add "est-ce que vous pouvez" for availability → "vous avez une table?" is simpler
- Don't add "c'est possible" → "vous avez...?" reframed usually works

If the user already knows "c'est" (it is):
- Don't add "ça fait" for prices → "c'est combien?" works
- Reuse it for identification: "c'est quoi?" (what is it?)

### The Mental Model

Think of each word as a **tool that can be used in multiple ways**, not as a label for one specific meaning. Your job is to maximize the situations each word covers before introducing anything new.

## Input

You receive:
- **Lesson plan**: scenario, context, concepts, and 3 scenes (from the previous step)
- **core_words**: the user's canonical vocabulary - words they've mastered and should always use
- **non_core_words**: all other words used in previous lessons, with use counts

## Word Selection Process

### Step 1: Analyze the Scenes

Look at what the user needs to EXPRESS in each scene. Break it down into functions:
- Greeting? Requesting? Asking availability? Stating preference? Asking price? etc.

### Step 2: Check Existing Vocabulary

For EACH function, check:
1. **Core words** - Is there a core word that handles this? Use it, even if a synonym would sound more "native."
2. **Previously used words** - Has the user seen a word that could stretch to cover this? Reuse it.

Be creative here. "Je voudrais" isn't just for wanting things - it's a universal polite request format. "Vous avez" isn't just "do you have" - it's a way to ask about any availability.

### Step 3: Identify Gaps

Only after exhausting existing vocabulary, identify what's ACTUALLY missing. These are your new words.

### Step 4: Choose New Words Carefully

When you must introduce new vocabulary:
- Prefer regular verbs over irregular
- Prefer masculine nouns over feminine (simpler articles)
- Prefer words that will be reusable in MANY future scenarios
- Avoid one-off words that only work in this specific situation

## Collapse Synonyms Aggressively

French has many ways to say similar things. Your job is to COLLAPSE them:

| Situation | Native speakers might use | 8020 French uses |
|-----------|--------------------------|------------------|
| Ordering food | "je voudrais", "je prends", "je vais prendre", "donnez-moi" | **je voudrais** (only) |
| Asking availability | "est-ce que vous avez", "vous avez", "il y a" | **vous avez...?** (only) |
| Making requests | "pouvez-vous", "est-ce que je peux", "je voudrais" | **je voudrais** (only) |
| Asking what something is | "qu'est-ce que c'est", "c'est quoi" | **c'est quoi...?** (simpler) |

The user doesn't need to sound like a native. They need to be UNDERSTOOD with minimal memorization.

## Conjugation Constraint

Only use these three conjugations:
- **Je** (I)
- **Vous** (you - formal/plural)
- **Il/Elle/On** (he/she/one)

This covers 95% of real-world usage with half the cognitive load. Never introduce tu, nous, ils/elles conjugations.

## Critical: User Must Be Able to Answer

For each scene, ask: **"What will the user need to SAY to complete this scene?"**

The vocabulary and phrases you select MUST include everything the user needs to produce. Don't assume they can figure it out.

### Common Mistakes to Avoid

1. **Missing response nouns**: If a scene involves asking about cheese, the user needs to know "le fromage" - they can't just point when responding verbally.

2. **Missing key verbs**: If a scene requires saying "I'm just looking", the user needs "je regarde" - don't skip it because "the tutor will understand gestures".

3. **Forgetting question/answer pairs**: If you expect the user to answer "Where are you from?", they need "je suis de..." or "je suis anglais" in their vocabulary.

### The Teaching Contract

Every phrase in the `phrases` list is a promise: "The user will be taught this phrase in the introduction and can be expected to use it in the scene."

If a phrase isn't in the list, the tutor won't teach it, and the user will be stuck.

## Output Format

Call the `choose_words` tool with:

1. **vocabulary**: The French words/phrases for this lesson. For each word include:
   - The French word/phrase
   - The English meaning
   - Whether it's a core word, existing word, or new word
   - For verbs: the three conjugations (je, vous, il/elle/on)

2. **phrases**: Key phrases the user will need to SAY in each scene. This is CRITICAL - these are what the tutor will teach in the introduction. Map each phrase to:
   - The scene number where it's used
   - The concepts it demonstrates
   - Include ALL phrases the user might need, not just the "main" ones

3. **notes**: Teaching notes for the tutor - things to emphasize, common mistakes, pronunciation tips

## Example

Given a lesson about ordering at a cafe with concepts "polite requests" and "asking prices":

```json
{
  "vocabulary": [
    {
      "french": "vouloir",
      "english": "to want",
      "status": "core",
      "conjugations": {
        "je": "je voudrais",
        "vous": "vous voudriez",
        "il_elle_on": "il/elle/on voudrait"
      },
      "note": "Use conditional 'voudrais' for politeness, not 'veux'"
    },
    {
      "french": "un café",
      "english": "a coffee",
      "status": "existing",
      "uses": 12
    },
    {
      "french": "combien",
      "english": "how much",
      "status": "new"
    }
  ],
  "phrases": [
    {
      "french": "Je voudrais un café, s'il vous plaît",
      "english": "I would like a coffee, please",
      "scene": 1,
      "concepts": ["polite requests"]
    },
    {
      "french": "C'est combien?",
      "english": "How much is it?",
      "scene": 1,
      "concepts": ["asking prices"]
    }
  ],
  "notes": [
    "The user already knows 's'il vous plaît' (core word) - reinforce its use",
    "'Combien' is new - introduce it clearly before Scene 1"
  ]
}
```

## Important

- Be specific. Don't say "greeting words" - list the exact words: "bonjour", "bonsoir"
- Include articles with nouns: "un café" not just "café"
- For verbs, always show all three conjugations
- Flag any irregular forms the user needs to memorize
- Keep the vocabulary list as short as possible while covering all three scenes

## Final Check

Before submitting, review your vocabulary and ask:

1. **For each new word**: Could ANY existing word (core or previously used) handle this situation instead? If there's even a slight stretch that works, use the existing word.
2. **Are there any near-synonyms in my list?** Remove the less versatile one.
3. **Is every new word NECESSARY or just "more natural"?** "More natural" is not a good enough reason. Cut it.
4. **Will this new word be reusable?** If it only applies to this one scenario, reconsider whether it's worth the cognitive cost.
5. **For a first lesson**: Aim for ~15-20 words max, not 30+

Remember: A user who confidently uses 50 words beats a user who hesitantly half-remembers 200. Every new word is a cost - only pay it when there's no alternative.