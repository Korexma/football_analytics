# migrate_match.py

import sqlite3
import mysql.connector
from config.settings import sqlite_db_path, mysql_config  # ✅ Import settings from centralized config
from utils.logger import get_logger

# Initialize module-specific logger
logger = get_logger(__name__)


def migrate_match_data():
    """
    Migrates data from the SQLite 'Match' table into the MySQL 'Matches' table.
    Steps:
    1. Connect to SQLite and MySQL.
    2. Disable foreign key checks.
    3. Truncate the MySQL Matches table.
    4. Re-enable foreign key checks.
    5. Extract Match from SQLite.
    6. Insert into MySQL.
    7. Commit changes.
    8. Close connections.
    """

    # --- Connect to SQLite ---
    sqlite_conn = sqlite3.connect(sqlite_db_path)
    sqlite_cursor = sqlite_conn.cursor()

    # --- Connect to MySQL ---
    mysql_conn = mysql.connector.connect(**mysql_config)
    mysql_cursor = mysql_conn.cursor()

    try:
        logger.info("🔧 Resetting the MySQL 'Matches' table...")

        # --- Step 1: Disable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

        # --- Step 2: Truncate Matches table ---
        mysql_cursor.execute("TRUNCATE TABLE Matches")

        # --- Step 3: Re-enable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        logger.info("✅ Matches table truncated successfully.")

        # --- Step 4: Extract Matches data from SQLite ---
        logger.info("📦 Extracting Match from SQLite...")
        sqlite_cursor.execute("""
            SELECT id, country_id, league_id, season, stage, 
            date, match_api_id, home_team_api_id, away_team_api_id,
            home_team_goal, away_team_goal
            FROM Match         
        """)
        matches = sqlite_cursor.fetchall()
        logger.info(f"🔍 Found {len(matches)} matches to migrate.")

        # --- Step 5: Insert into MySQL ---
        insert_query = """
            INSERT INTO Matches (
            id, country_id, league_id, season, matchday, 
            date, match_api_id, home_team_api_id, away_team_api_id,
            home_team_goal, away_team_goal
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        for (
            id, country_id, league_id, season, stage, 
            date, match_api_id, home_team_api_id, away_team_api_id, 
            home_team_goal, away_team_goal
            ) in matches:
                matchday = stage # 'stage' from sqlite is equivalent to 'matchday' in MySQL
                mysql_cursor.execute(insert_query, (
                id, country_id, league_id, season, matchday,
                date, match_api_id, home_team_api_id, away_team_api_id,
                home_team_goal, away_team_goal
            ))
                
        # --- Step 6: Commit changes ---
        mysql_conn.commit()
        logger.info(f"✅ Successfully inserted {len(matches)} matches into MySQL.")

    except Exception as e:
        logger.error(f"❌ An error occured during matches migration: {e}")
        mysql_conn.rollback()

    finally:
        # --- Step 7: Close connections ---
        sqlite_cursor.close()
        sqlite_conn.close()
        mysql_cursor.close()
        mysql_conn.close()
        logger.info("🔒 Database connections closed.")


# Direct script execution
if __name__ == "__main__":
    migrate_match_data()