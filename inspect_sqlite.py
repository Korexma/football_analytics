import sqlite3

# Replace path if needed
db_path = "database.sqlite"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# List all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [row[0] for row in cursor.fetchall()]
print("Found tables:", tables)

for tbl in tables:
    cursor.execute(f"PRAGMA table_info({tbl});")
    schema = cursor.fetchall()
    print(f"\nSchema of {tbl}:", schema)

    cursor.execute(f"SELECT * FROM {tbl} LIMIT 5;")
    sample = cursor.fetchall()
    print(f"Sample rows from {tbl}:", sample)

conn.close()
