import os
import json
import sqlite3

# Database connection
conn = sqlite3.connect("../database/phonepe.db")
cursor = conn.cursor()

# Dataset path
path = "../data/map/user/hover/country/india/state"

# Traverse states
for state in sorted(os.listdir(path)):

    state_path = os.path.join(path, state)

    if not os.path.isdir(state_path):
        continue

    # Traverse years
    for year in sorted(os.listdir(state_path)):

        year_path = os.path.join(state_path, year)

        if not os.path.isdir(year_path):
            continue

        # Traverse quarter files
        for file in sorted(os.listdir(year_path)):

            if file.endswith(".json"):

                quarter = file.replace(".json", "")

                json_path = os.path.join(year_path, file)

                try:

                    with open(json_path, "r") as f:

                        data = json.load(f)

                    hover_data = data["data"].get("hoverData")

                    if hover_data:

                        # hover_data is a dictionary
                        for district, values in hover_data.items():

                            registered_users = values.get("registeredUsers")
                            app_opens = values.get("appOpens")

                            cursor.execute("""
                            INSERT INTO map_user(
                                state,
                                year,
                                quarter,
                                district,
                                registered_users,
                                app_opens
                            )
                            VALUES (?, ?, ?, ?, ?, ?)
                            """, (
                                state,
                                int(year),
                                int(quarter),
                                district,
                                registered_users,
                                app_opens
                            ))

                except Exception as e:

                    print(f"Error processing {json_path}")
                    print(e)

conn.commit()
conn.close()

print("Map user data inserted successfully!")