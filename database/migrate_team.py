# migrate_team.py

import sqlite3
import mysql.connector
from config.settings import sqlite_db_path, mysql_config  # ✅ Import settings from centralized config
from utils.logger import get_logger

# Initialize module-specific logger
logger = get_logger(__name__)


def migrate_team_data():
    """
    Migrates data from the SQLite 'Team' table into the MySQL 'Team' table.
    This process includes:
    1. Connect to SQLite and MySQL.
    2. Disabling and re-enabling foreign key checks.
    3. Truncating the MySQL team table.
    4. Mapping team_api_id to country_id.
    5. Extracting teams from SQLite.
    6. Inserting data into MySQL.
    7. Committing changes.
    8. Closing connections.
    """

    # --- Connect to SQLite ---
    sqlite_conn = sqlite3.connect(sqlite_db_path)
    sqlite_cursor = sqlite_conn.cursor()

    # --- Connect to MySQL ---
    mysql_conn = mysql.connector.connect(**mysql_config)
    mysql_cursor = mysql_conn.cursor()

    try:
        logger.info("🔧 Resetting the MySQL 'Team' table...")

        # --- Step 1: Disable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

        # --- Step 2: Truncate MySQL team table ---
        mysql_cursor.execute("TRUNCATE TABLE Team")

        # --- Step 3: Re-enable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        logger.info("✅ Team table truncated successfully.")

        # --- Step 4: Build team_api_id → country_id map from Match table ---
        logger.info("🧭 Mapping teams to their countries from Match table...")
        sqlite_cursor.execute("""
            SELECT home_team_api_id, country_id FROM Match
            UNION
            SELECT away_team_api_id, country_id FROM Match
        """)
        mapping_rows = sqlite_cursor.fetchall()

        team_country_map = {}
        for team_api_id, country_id in mapping_rows:
            if team_api_id not in team_country_map:
                team_country_map[team_api_id] = country_id

        logger.debug(f"Mapped {len(team_country_map)} teams to countries.")

        # --- Step 5: Extract teams from SQLite ---
        logger.info("📦 Extracting team data from SQLite...")
        sqlite_cursor.execute("SELECT id, team_api_id, team_long_name, team_short_name FROM Team")
        teams = sqlite_cursor.fetchall()
        logger.info(f"🔍 Found {len(teams)} teams to migrate.")

        # --- Step 6: Insert teams into MySQL ---
        insert_query = """
            INSERT INTO Team (id, team_api_id, team_long_name, team_short_name, country_id)
            VALUES (%s, %s, %s, %s, %s)
        """

        inserted_count = 0
        for team_id, team_api_id, long_name, short_name in teams:
            country_id = team_country_map.get(team_api_id)  # May be None
            mysql_cursor.execute(insert_query, (team_id, team_api_id, long_name, short_name, country_id))
            inserted_count += 1

        # --- Step 7: Commit transaction ---
        mysql_conn.commit()
        logger.info(f"✅ Successfully inserted {inserted_count} teams into MySQL.")

    except Exception as e:
        logger.error(f"❌ An error occurred during team migration: {e}")
        mysql_conn.rollback()

    finally:
        # --- Step 8: Close database connections ---
        sqlite_cursor.close()
        sqlite_conn.close()
        mysql_cursor.close()
        mysql_conn.close()
        logger.debug("🔒 All database connections closed.")


# --- Direct script run ---
if __name__ == "__main__":
    migrate_team_data()
