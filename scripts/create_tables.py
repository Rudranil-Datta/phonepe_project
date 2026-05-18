import sqlite3

conn = sqlite3.connect("../database/phonepe.db")

cursor = conn.cursor()

# Aggregated User
cursor.execute("""
CREATE TABLE IF NOT EXISTS aggregated_user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    brand TEXT,
    user_count INTEGER,
    percentage REAL
)
""")

# Aggregated Transaction
cursor.execute("""
CREATE TABLE IF NOT EXISTS aggregated_transaction(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    transaction_type TEXT,
    transaction_count INTEGER,
    transaction_amount REAL
)
""")

# Aggregated Insurance
cursor.execute("""
CREATE TABLE IF NOT EXISTS aggregated_insurance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    insurance_type TEXT,
    insurance_count INTEGER,
    insurance_amount REAL
)
""")

# Map Transaction
cursor.execute("""
CREATE TABLE IF NOT EXISTS map_transaction(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    district TEXT,
    transaction_count INTEGER,
    transaction_amount REAL
)
""")

# Map User
cursor.execute("""
CREATE TABLE IF NOT EXISTS map_user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    district TEXT,
    registered_users INTEGER,
    app_opens INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS map_insurance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    district TEXT,
    latitude REAL,
    longitude REAL,
    insurance_metric REAL
)
""")

# Top Transaction
cursor.execute("""
CREATE TABLE IF NOT EXISTS top_transaction(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    district TEXT,
    pincode TEXT,
    transaction_count INTEGER,
    transaction_amount REAL
)
""")

# Top User
cursor.execute("""
CREATE TABLE IF NOT EXISTS top_user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    district TEXT,
    pincode TEXT,
    registered_users INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS top_insurance(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    quarter INTEGER,
    district TEXT,
    pincode TEXT,
    insurance_count INTEGER,
    insurance_amount REAL
)
""")

conn.commit()
conn.close()

print("All tables created successfully!")