# football_analytics/database/master_migrate.py

# --- Standard Library Imports ---
import argparse  # Allows handling command-line arguments for flexibility

# --- Custom Module Imports ---
from utils.logger import get_logger  # Custom logger for consistent log formatting

# --- Initialize module-specific logger ---
logger = get_logger(__name__)

# --- Migration Functions ---
# Import the individual table migration scripts
from database.migrate_country import migrate_country_data
from database.migrate_league import migrate_league_data
from database.migrate_team import migrate_team_data
from database.migrate_match import migrate_match_data

# --- Migration Registry ---
# Maps migration names to corresponding functions for dynamic execution
MIGRATIONS = {
    "country": migrate_country_data,
    "league": migrate_league_data,
    "team": migrate_team_data,
    "match": migrate_match_data,
}

def run_all_migrations():
    """
    Run all migration scripts in sequence.
    Logs progress and handles errors for each migration independently.
    """
    logger.info("🚀 Starting full database migration process...\n")

    # Loop through and run each migration one by one
    for name, func in MIGRATIONS.items():
        try:
            logger.debug(f"Running {name.capitalize()} migration...")
            func()  # Run the actual migration
            logger.info(f"✅ {name.capitalize()} migration completed.")
        except Exception as e:
            logger.error(f"❌ {name.capitalize()} migration failed: {e}")

    logger.info("🎉 All migrations completed.")

def run_specific_migration(name):
    """
    Run a single migration script based on the provided name.
    If name is not valid, log an error and exit.
    """
    if name not in MIGRATIONS:
        logger.error(f"❌ Unknown migration: {name}")
        return

    try:
        logger.info(f"🚀 Running {name} migration...")
        MIGRATIONS[name]()  # Run selected migration
        logger.info(f"✅ {name.capitalize()} migration completed.")
    except Exception as e:
        logger.error(f"❌ {name.capitalize()} migration failed: {e}")

if __name__ == "__main__":
    # --- Command-Line Interface ---
    # Allow user to optionally run only one migration script
    parser = argparse.ArgumentParser(description="Run database migration scripts.")
    parser.add_argument(
        "--only",
        nargs="+", # It accepts one or more migration names, returned as a list
        choices=list(MIGRATIONS.keys()) + ["all"],  # Only allow valid migration names and adds "all" as a special keyword
        help="Run one or more specific migrations (e.g. --only team match), or --only all to run all migrations."
    )

    # Parse command-line arguments
    args = parser.parse_args()

    # Decide based on the user's input
    if args.only:
        if "all" in args.only:
            run_all_migrations()
        else:
            for name in args.only:
                run_specific_migration(name)
    else:
        run_all_migrations()
