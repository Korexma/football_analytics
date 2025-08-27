# migrate_country.py

import sqlite3
import mysql.connector
from config.settings import sqlite_db_path, mysql_config  # ✅ Import settings from centralized config
from utils.logger import get_logger

# Initialize a logger specific to this module
logger = get_logger(__name__)


def migrate_country_data():
    """
    Migrates data from the SQLite 'Country' table into the MySQL 'Country' table.
    Steps:
    1. Connect to SQLite and MySQL.
    2. Disable foreign key checks.
    3. Truncate the MySQL Country table.
    4. Re-enable foreign key checks.
    5. Extract countries from SQLite.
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
        logger.info("🔧 Resetting the MySQL 'Country' table...")

        # --- Step 1: Disable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

        # --- Step 2: Truncate existing data ---
        mysql_cursor.execute("TRUNCATE TABLE Country")

        # --- Step 3: Re-enable foreign key checks ---
        mysql_cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        logger.info("✅ Country table truncated successfully.")

        # --- Step 4: Extract countries from SQLite ---
        logger.info("📦 Extracting countries from SQLite...")
        sqlite_cursor.execute("SELECT id, name FROM Country")
        countries = sqlite_cursor.fetchall()
        logger.info(f"🔍 Found {len(countries)} countries to migrate.")

        # --- Step 5: Prepare insert query and insert into MySQL ---
        insert_query = """
            INSERT INTO Country (id, country_short_name, country_long_name)
            VALUES (%s, %s, %s)
        """

        for country_id, country_name in countries:
            short_name = country_name[:3].upper() if country_name else "UNK"  # Default to 'UNK' if name is empty
            mysql_cursor.execute(insert_query, (country_id, short_name, country_name))

        # --- Step 6: Commit changes ---
        mysql_conn.commit()
        logger.info(f"✅ Successfully inserted {len(countries)} countries into MySQL.")

    except Exception as e:
        logger.error(f"❌ An error occurred during country migration: {e}")
        mysql_conn.rollback()

    finally:
        # --- Step 7: Close database connections ---
        sqlite_cursor.close()
        sqlite_conn.close()
        mysql_cursor.close()
        mysql_conn.close()
        logger.debug("🔒 All database connections closed.")


# Direct execution
if __name__ == "__main__":
    migrate_country_data()
