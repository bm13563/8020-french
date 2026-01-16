#!/bin/bash

set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

case "$1" in
    setup)
        echo "Setting up 8020 French..."

        # Create virtual environment if it doesn't exist
        if [ ! -d ".venv" ]; then
            echo "Creating virtual environment..."
            python3 -m venv .venv
        fi

        # Install dependencies
        echo "Installing dependencies..."
        .venv/bin/pip install --quiet gTTS requests

        # Initialize database
        echo "Initializing database..."
        .venv/bin/python db.py

        # Seed scenarios if database is empty
        .venv/bin/python -c "
from db import get_connection

conn = get_connection()
cursor = conn.cursor()
cursor.execute('SELECT COUNT(*) FROM scenarios')
count = cursor.fetchone()[0]

if count == 0:
    scenarios = [
        'Ordering a coffee and croissant at a Parisian café',
        'Buying bread and pastries at a boulangerie',
        'Ordering lunch at a casual bistro',
        'Buying a newspaper and snacks at a tabac',
        'Ordering at a food market stall',
        'Paying for items at a supermarket checkout',
        'Buying a metro ticket from the machine',
        'Asking for directions to the train station',
        'Buying a train ticket at the SNCF counter',
        'Checking into a hotel and asking about amenities'
    ]
    for scenario in scenarios:
        cursor.execute('INSERT INTO scenarios (scenario_english) VALUES (?)', (scenario,))
    conn.commit()
    print('Seeded', len(scenarios), 'starter scenarios')
else:
    print('Database already has', count, 'scenarios')

conn.close()
"
        echo ""
        echo "Setup complete! Open this folder in Claude Code to start learning."
        ;;
    reset-database)
        rm -f french.db
        .venv/bin/python db.py
        .venv/bin/python -c "
from db import get_connection

scenarios = [
    'Ordering a coffee and croissant at a Parisian café',
    'Buying bread and pastries at a boulangerie',
    'Ordering lunch at a casual bistro',
    'Buying a newspaper and snacks at a tabac',
    'Ordering at a food market stall',
    'Paying for items at a supermarket checkout',
    'Buying a metro ticket from the machine',
    'Asking for directions to the train station',
    'Buying a train ticket at the SNCF counter',
    'Checking into a hotel and asking about amenities'
]

conn = get_connection()
cursor = conn.cursor()

for scenario in scenarios:
    cursor.execute('INSERT INTO scenarios (scenario_english) VALUES (?)', (scenario,))

conn.commit()
conn.close()

print('Database reset and seeded with', len(scenarios), 'scenarios')
"
        ;;
    delete-statefiles)
        rm -f *_pipeline_state.pkl
        echo "State files deleted"
        ;;
    tidy-last-session)
        .venv/bin/python -c "
from db import get_connection

conn = get_connection()
cursor = conn.cursor()

# Get the last session id
cursor.execute('SELECT MAX(session_id) FROM sessions')
row = cursor.fetchone()
last_session_id = row[0] if row else None

if last_session_id is None:
    print('No sessions to delete')
else:
    # Delete related data
    cursor.execute('DELETE FROM scenes WHERE session_id = ?', (last_session_id,))
    cursor.execute('DELETE FROM word_uses WHERE session_id = ?', (last_session_id,))
    cursor.execute('DELETE FROM user_questions WHERE session_id = ?', (last_session_id,))
    cursor.execute('DELETE FROM sessions WHERE session_id = ?', (last_session_id,))
    conn.commit()
    print(f'Deleted session {last_session_id} and related data')

conn.close()
"
        ;;
    *)
        echo "Usage: $0 {setup|reset-database|delete-statefiles|tidy-last-session}"
        exit 1
        ;;
esac
