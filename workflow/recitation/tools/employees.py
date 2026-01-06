import pandas as pd

# Mock Employee Directory
EMPLOYEES = [
    {"name": "Alice", "role": "Engineer", "email": "aliceA@path.com"},
    {"name": "Bob", "role": "Manager", "email": "bobB@path.com"},
    {"name": "Charlie", "role": "Designer", "email": "charlieC@path.com"}
]

def get_team_members():
    """
    Returns list of team members attending the conference.
    """
    return EMPLOYEES


