import sqlite3

# Database connection
conn = sqlite3.connect("../database/phonepe.db")

cursor = conn.cursor()

# =========================================
# COUNTRY AGGREGATED USER
# =========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS country_aggregated_user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    quarter INTEGER,
    brand TEXT,
    user_count INTEGER,
    percentage REAL
)
""")

# =========================================
# COUNTRY AGGREGATED TRANSACTION
# =========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS country_aggregated_transaction(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    quarter INTEGER,
    transaction_type TEXT,
    transaction_count INTEGER,
    transaction_amount REAL
)
""")

# =========================================
# COUNTRY AGGREGATED INSURANCE
# =========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS country_aggregated_insurance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    quarter INTEGER,
    insurance_type TEXT,
    insurance_count INTEGER,
    insurance_amount REAL
)
""")

# =========================================
# COUNTRY MAP USER
# =========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS country_map_user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    quarter INTEGER,
    region TEXT,
    registered_users INTEGER,
    app_opens INTEGER
)
""")

# =========================================
# COUNTRY TOP USER
# =========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS country_top_user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER,
    quarter INTEGER,
    region TEXT,
    registered_users INTEGER
)
""")

conn.commit()
conn.close()

print("Country-level tables created successfully!")