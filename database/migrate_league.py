# migrate_league.py

import sqlite3
import mysql.connector
from config.settings import sqlite_db_path, mysql_config  # ✅ Import settings from centralized config
from utils.logger import get_logger

# Module-specific logger
logger = get_logger(__name__)


def migrate_league_data():
    """
    Migrates data from the SQLite 'League' table into the MySQL 'League' table.
    Steps:
    1. Connect to SQLite and MySQL.
    2. Disable foreign key checks.
    3. Truncate the MySQL League table.
    4. Re-enable foreign key checks.
    5. Extract leagues from SQLite.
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
        logger.info("🔧 Resetting the MySQL 'League' table...")

        # --- Step 1: Disable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

        # --- Step 2: Truncate League table ---
        mysql_cursor.execute("TRUNCATE TABLE League")

        # --- Step 3: Re-enable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        logger.info("✅ League table truncated successfully.")

        # --- Step 4: Extract league data from SQLite ---
        logger.info("📦 Extracting leagues from SQLite...")
        sqlite_cursor.execute("SELECT id, country_id, name FROM League")
        leagues = sqlite_cursor.fetchall()
        logger.info(f"🔍 Found {len(leagues)} leagues to migrate.")

        # --- Step 5: Insert into MySQL ---
        insert_query = """
            INSERT INTO League (id, country_id, league_name)
            VALUES (%s, %s, %s)
        """

        for league_id, country_id, league_name in leagues:
            mysql_cursor.execute(insert_query, (league_id, country_id, league_name))

        # --- Step 6: Commit transaction ---
        mysql_conn.commit()
        logger.info(f"✅ Successfully inserted {len(leagues)} leagues into MySQL.")

    except Exception as e:
        logger.error(f"❌ An error occurred during league migration: {e}")
        mysql_conn.rollback()

    finally:
        # --- Step 7: Close all database connections ---
        sqlite_cursor.close()
        sqlite_conn.close()
        mysql_cursor.close()
        mysql_conn.close()
        logger.debug("🔒 All database connections closed.")


# Direct script execution
if __name__ == "__main__":
    migrate_league_data()
