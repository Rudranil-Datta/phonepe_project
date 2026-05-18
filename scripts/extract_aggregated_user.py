import os
import json
import sqlite3

# Database connection
conn = sqlite3.connect("../database/phonepe.db")
cursor = conn.cursor()

# Dataset path
path = "../data/aggregated/user/country/india/state"

# Traverse all states
for state in os.listdir(path):

    state_path = os.path.join(path, state)

    if not os.path.isdir(state_path):
        continue

    # Traverse years
    for year in os.listdir(state_path):

        year_path = os.path.join(state_path, year)

        if not os.path.isdir(year_path):
            continue

        # Traverse quarter JSON files
        for file in os.listdir(year_path):

            if file.endswith(".json"):

                quarter = file.replace(".json", "")

                json_path = os.path.join(year_path, file)

                try:

                    with open(json_path, "r") as f:
                        data = json.load(f)

                    users = data["data"].get("usersByDevice")

                    if users:

                        for item in users:

                            brand = item.get("brand")
                            count = item.get("count")
                            percentage = item.get("percentage")

                            cursor.execute("""
                            INSERT INTO aggregated_user(
                                state,
                                year,
                                quarter,
                                brand,
                                user_count,
                                percentage
                            )
                            VALUES (?, ?, ?, ?, ?, ?)
                            """, (
                                state,
                                int(year),
                                int(quarter),
                                brand,
                                count,
                                percentage
                            ))

                except Exception as e:

                    print(f"Error processing {json_path}")
                    print(e)

conn.commit()
conn.close()

print("Aggregated user data inserted successfully!")