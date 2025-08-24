import json

# Step 1: Open and load the JSON file
with open('matches.json', 'r') as file:
    matches = json.load(file)

# Step 2: Print summary of each match
for match in matches:
    print(f"{match['home_team']} vs {match['away_team']} on {match['date']} → {match['home_team_score']} - {match['away_team_score']}")