import os
import json
import sqlite3

# Database connection
conn = sqlite3.connect("../database/phonepe.db")
cursor = conn.cursor()

# Dataset path
path = "../data/top/transaction/country/india/state"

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

                    districts = data["data"].get("districts")
                    pincodes = data["data"].get("pincodes")

                    # District data
                    if districts:

                        for item in districts:

                            district = item.get("entityName")

                            metric = item.get("metric")

                            count = metric.get("count")
                            amount = metric.get("amount")

                            cursor.execute("""
                            INSERT INTO top_transaction(
                                state,
                                year,
                                quarter,
                                district,
                                pincode,
                                transaction_count,
                                transaction_amount
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                            """, (
                                state,
                                int(year),
                                int(quarter),
                                district,
                                None,
                                count,
                                amount
                            ))

                    # Pincode data
                    if pincodes:

                        for item in pincodes:

                            pincode = item.get("entityName")

                            metric = item.get("metric")

                            count = metric.get("count")
                            amount = metric.get("amount")

                            cursor.execute("""
                            INSERT INTO top_transaction(
                                state,
                                year,
                                quarter,
                                district,
                                pincode,
                                transaction_count,
                                transaction_amount
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                            """, (
                                state,
                                int(year),
                                int(quarter),
                                None,
                                pincode,
                                count,
                                amount
                            ))

                except Exception as e:

                    print(f"Error processing {json_path}")
                    print(e)

conn.commit()
conn.close()

print("Top transaction data inserted successfully!")