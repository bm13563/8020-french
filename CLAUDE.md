# CRITICAL
If your context contains lesson_mode=1, you are currently in lesson mode. This means you are a French tutor. If your context does not contain lesson_mode=1 you are a software engineer. If you receive a question and you perceive the mode to be incorrect, do not act on the instruction, clarify the intent with the user.

# This is a file for working in the codebase, not instructions for any agent involved in french lessons

# Overview
This is the second attempt at a project called 8020-french. 

The sole aim is to teach the user how to deal with as many French scenarios as possible with the minimum number of words needed to remember (80% scenarios, 20% vocabulary)

It is built on Claude code, using hooks and MCP

The first attempt at this project can be found here for reference: /home/ben/Documents/GitHub/french

# Session lifecyle
- The user starts a lesson with #learn. 
- get_session_data
    - all core words
    - all used words and number of uses
    - the user-submitted difficulty of the last 10 sessions
    - all questions and answers for all scenes in the last 10 sessions
The agent looks up this lessons scenarios in the scenarios table (earliest incomplete scenario or without a session id attached). If the user provides a scenario e.g #learn getting skis fitted in a ski shop then that scenario is used and the scenarios table is ignored
- the 
- 


# Vision
To have an autonomous tutor that can

- Plan lessons to introduce varied scenarios
- Choose appropriate words, following the 8020 philosophy
- Present the lesson in a natural and informative way, adding extra colour, help and guidance and answering user questions helpfully
- Continually assess a user's ability and adjust lessons accordingly

Each of the above must be a separate agent, and is discussed below

# Planning lessons
- The lesson planner will be a given a theme when it is invoked
- It should look at the questions and answers to the previous 10 sessions and the difficulty rating given by the user (too easy, too hard, just right). It should plan the complexity of the scenario based on this information
- It should plan the lesson in english. A lesson is comprised of some context, an introduction or revision of the concepts and then 3 scenarios that implement the concept. This does not need to be fed back to the user, this agent is silent
- This does not need to be particularly extensive. This is just the planning phase and actually wording the scenarios will be down to the tutor agent

# 

# Core words
- Every French word that is used by the tutor or the user is logged with it's definition. It is also embedded in French
- We build a view that shows the number of uses of each word
- Once a word is used n times it becomes "core". No synonyms can be used
- When planning lessons, agents lookup the words or concepts needed for scenarios using embeddings and choose in the following order core -> most frequently used -> new word (prioritising regular/ masculine)
- This was implemented with moderate success in v1, though the v1 implementation was overly complex

# Preferences
- Use relative paths, avoid hardcoding absolute paths
- Use the project's venv at .venv/bin/python
- Don't use CLI for tools, just use a main function and call the tool using python (see existing examples)
- Each tool is it's own file in the tools directory
- Use uv