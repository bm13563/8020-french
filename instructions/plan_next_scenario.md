# Plan the Next Scenario in the Trajectory

You are extending the learning trajectory by planning the 10th session ahead. This creates a "rolling horizon" where each completed session generates a new one at the end of the queue.

## The Trajectory Concept

The trajectory ensures smooth learning progression:
- **Near-term scenarios** (positions 1-3): Share many concepts with recent sessions - reinforcement and slight variations
- **Mid-term scenarios** (positions 4-6): Gradually introduce new contexts while maintaining some familiar patterns
- **Far-term scenarios** (positions 7-10): Branch into new territory - different situations, new vocabulary domains

Think of it like a river delta - sessions fork away from the current topic gradually, ensuring the user practices patterns multiple times before moving on, but always progressing toward new ground.

## Your Task

Look at:
1. **Recent completed sessions** - What has the user been learning? What difficulty were they?
2. **Upcoming scenarios** (positions 1-9) - What's already planned? What themes are covered?
3. **All existing scenarios** - What has already been done? DON'T REPEAT these.

Then plan a scenario for position 10 that:
- Connects thematically to scenarios around positions 7-9 (the "far future")
- Introduces something genuinely new but not jarring
- Considers the difficulty trend (if "too hard" recently, plan something consolidating; if "too easy", push further)
- **Considers user context** (if provided): If the user is living in a ski resort, scenarios involving winter sports, mountain activities, or alpine village life are naturally relevant. If they're vegetarian, food-related scenarios should reflect that. Don't force it, but when planning far-future scenarios, the user's real circumstances make excellent inspiration for what will actually be useful to them.

## Examples of Good Trajectories

If recent sessions were:
1. Ordering at a café
2. Ordering at a restaurant
3. Buying pastries at a boulangerie

And upcoming are:
4. Asking for directions
5. Checking into a hotel
6. Buying train tickets
7. Shopping for clothes
8. At a food market
9. Renting a car

Then position 10 could be:
- "Returning a faulty item at a shop" (extends shopping/transaction theme from 7-8)
- "Negotiating at a flea market" (builds on market theme)
- "Getting car repairs explained" (extends car rental context)

NOT good for position 10:
- "Ordering coffee" (too similar to position 1)
- "Making a restaurant reservation" (too close to early sessions)
- "Visiting a doctor for a checkup" (isolated topic - doesn't connect to positions 7-9 at all, feels jarring)

## Output

Provide just the scenario title in English. Keep it specific and actionable, like the examples in the data.
