import json
import mysql.connector

# Load JSON data
with open('matches.json', 'r') as file:
    matches = json.load(file)

# Connect to MySQL
connection = mysql.connector.connect(
    host='localhost',
    user='korex',
    password='Sansbruit',
    database='football_data'
)
cursor = connection.cursor()

# Insert each match into the MySQL table
for match in matches:
    cursor.execute("""
        INSERT INTO matches (match_id, match_date, home_team, away_team, home_team_score, away_team_score, venue)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        match['match_id'],
        match['date'],
        match['home_team'],
        match['away_team'],
        match['home_team_score'],
        match['away_team_score'],
        match['venue']
    ))

connection.commit()
print("All matches loaded successfully!")

# Clean up
cursor.close()
connection.close()