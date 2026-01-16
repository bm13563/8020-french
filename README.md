# 8020 French

Learn French the 80/20 way: handle the most situations with the fewest words.

This is an AI French tutor that runs inside Claude Code. It teaches you practical French through realistic scenarios (ordering coffee, asking directions, checking into hotels) while keeping your vocabulary minimal and reusable.

> **Note:** This was primarily a personal experiment in building fine-grained AI workflows with Claude Code hooks and MCP. It works and is actually quite useful for learning French, but it's not a polished product. Works best with Opus, though Sonnet works too. Each lesson uses a fair amount of Claude Code usage - realistically this is only practical if you're on the Max plan.

## Setup

1. Install [Claude Code](https://claude.ai/code) if you haven't already
2. Clone this repository
3. Run setup:
   ```bash
   chmod +x ctl.sh
   ./ctl.sh setup
   ```
4. Open the folder in Claude Code

## Starting a Lesson

Type `#learn` to start a lesson. The tutor will:
- Pick a scenario from your learning trajectory
- Introduce the concepts you'll practice
- Guide you through 3 scenes where you practice real conversations

You can also request a specific scenario:
```
#learn ordering ski equipment
#learn asking about vegetarian options at a restaurant
```

## During a Lesson

### Answering Questions

When the tutor asks you something in French, respond with:
```
#answer je voudrais un café, s'il vous plaît
```

### Other Commands

- `#continue` - Move to the next scene
- `#repeat` - Hear the last French audio again
- `#ask [question]` - Ask the tutor a question (in English). Use this when you're confused about grammar, pronunciation, vocabulary, or anything else
- `#done [difficulty]` - End the session. Add a difficulty rating to help calibrate future lessons:
  - `#done too easy`
  - `#done just right`
  - `#done too hard`

## Personalizing Your Lessons

Edit `user_context.md` to add details about yourself. The tutor will naturally incorporate these when planning lessons.

Example:
```markdown
## My Context

I am vegetarian
I am staying in Nice for two weeks
I enjoy cycling
```

With this context, food scenarios will focus on vegetarian options, and scenarios might involve the local area or your interests.

## The 8020 Philosophy

The tutor enforces a minimal vocabulary approach:

- **Core words** are locked in once you've used them enough times. If "je voudrais" is your core phrase for "I would like", the tutor will redirect you if you try to use "je veux" instead.
- **One word, many situations** - The goal is confidence through consistency. You don't need 5 ways to order coffee; you need 1 way that works everywhere.
- **The tutor speaks naturally** - While your vocabulary is constrained, the tutor's French is not. You need to learn to understand real French, not textbook French.

## How It Works

Behind the scenes, the tutor:

- **Tracks your progress** - Every answer you give is logged. The system knows which words you've used, how often, and whether you got them right.
- **Adjusts to your level** - Your difficulty ratings (`too easy`, `just right`, `too hard`) directly influence future lessons. If you're struggling, scenarios get simpler. If you're breezing through, they get more challenging.
- **Builds your core vocabulary** - Words you use repeatedly get promoted to "core" status. Once a word is core, synonyms are discouraged to keep your vocabulary tight and consistent.
- **Plans a learning trajectory** - Scenarios are queued in a rolling horizon. Early scenarios reinforce recent learning; later ones branch into new territory. After each session, a new scenario is planned based on where you're heading.
- **Maintains a profile** - Your strengths, weaknesses, and learning style are tracked and updated after each session to inform future lesson planning.

## Maintenance Commands

If you need to fix something:

```bash
# Start fresh - wipes all progress and resets scenarios
./ctl.sh reset-database

# Clear stuck pipeline state (if a lesson got interrupted)
./ctl.sh delete-statefiles

# Delete just the last session (if something went wrong)
./ctl.sh tidy-last-session
```
