import sqlite3
import mysql.connector

# --- Connect to SQLite ---
sqlite_conn = sqlite3.connect("database.sqlite")
sqlite_cursor = sqlite_conn.cursor()

# --- Connect to MySQL ---
mysql_conn = mysql.connector.connect(
    host="localhost",
    user="korex",
    password="Sansbruit",
    database="football_data"
)
mysql_cursor = mysql_conn.cursor()

# --- Fetch sample data from SQLite's Match table ---
sqlite_cursor.execute("SELECT id, country_id, league_id, season, stage, date, match_api_id, home_team_api_id, away_team_api_id, home_team_goal, away_team_goal FROM Match LIMIT 5;")
rows = sqlite_cursor.fetchall()

# --- Print sample rows to confirm structure ---
for row in rows:
    print(row)

# --- Close only SQLite for now ---
sqlite_cursor.close()
sqlite_conn.close()
