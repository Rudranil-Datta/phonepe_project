import sqlite3
import pandas as pd

# Database connection
conn = sqlite3.connect("database/phonepe.db")

# -----------------------------------
# TABLE ROW COUNTS
# -----------------------------------

tables = [
    "aggregated_user",
    "aggregated_transaction",
    "aggregated_insurance",
    "map_user",
    "map_transaction",
    "map_insurance",
    "top_user",
    "top_transaction",
    "top_insurance"
]

print("\n==============================")
print("TABLE ROW COUNTS")
print("==============================")

for table in tables:

    query = f"""
    SELECT COUNT(*) AS total_rows
    FROM {table}
    """

    df = pd.read_sql(query, conn)

    print(f"\n{table}")
    print(df)


# -----------------------------------
# TOTAL APP OPENS
# -----------------------------------

print("\n==============================")
print("TOTAL APP OPENS")
print("==============================")

query = """
SELECT SUM(app_opens) AS total_app_opens
FROM map_user
"""

df = pd.read_sql(query, conn)

print(df)


# -----------------------------------
# SAMPLE APP OPEN RECORDS
# -----------------------------------

print("\n==============================")
print("SAMPLE APP OPEN RECORDS")
print("==============================")

query = """
SELECT
    state,
    district,
    year,
    quarter,
    registered_users,
    app_opens
FROM map_user
WHERE app_opens > 0
ORDER BY app_opens DESC
LIMIT 20
"""

df = pd.read_sql(query, conn)

print(df)


# -----------------------------------
# TOP STATES BY APP OPENS
# -----------------------------------

print("\n==============================")
print("TOP STATES BY APP OPENS")
print("==============================")

query = """
SELECT
    state,
    SUM(app_opens) AS total_app_opens
FROM map_user
GROUP BY state
ORDER BY total_app_opens DESC
LIMIT 10
"""

df = pd.read_sql(query, conn)

print(df)

conn.close()

print("\nDatabase verification completed successfully!")