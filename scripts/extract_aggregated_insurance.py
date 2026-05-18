import os
import json
import sqlite3

# Database connection
conn = sqlite3.connect("../database/phonepe.db")
cursor = conn.cursor()

# Dataset path
path = "../data/aggregated/insurance/country/india/state"

# Traverse states
for state in os.listdir(path):

    state_path = os.path.join(path, state)

    if not os.path.isdir(state_path):
        continue

    # Traverse years
    for year in os.listdir(state_path):

        year_path = os.path.join(state_path, year)

        if not os.path.isdir(year_path):
            continue

        # Traverse quarter files
        for file in os.listdir(year_path):

            if file.endswith(".json"):

                quarter = file.replace(".json", "")

                json_path = os.path.join(year_path, file)

                try:

                    with open(json_path, "r") as f:

                        data = json.load(f)

                    transactions = data["data"].get("transactionData")

                    if transactions:

                        for item in transactions:

                            insurance_type = item.get("name")

                            payment_data = item.get("paymentInstruments")

                            if payment_data:

                                for payment in payment_data:

                                    count = payment.get("count")
                                    amount = payment.get("amount")

                                    cursor.execute("""
                                    INSERT INTO aggregated_insurance(
                                        state,
                                        year,
                                        quarter,
                                        insurance_type,
                                        insurance_count,
                                        insurance_amount
                                    )
                                    VALUES (?, ?, ?, ?, ?, ?)
                                    """, (
                                        state,
                                        int(year),
                                        int(quarter),
                                        insurance_type,
                                        count,
                                        amount
                                    ))

                except Exception as e:

                    print(f"Error processing {json_path}")
                    print(e)

conn.commit()
conn.close()

print("Aggregated insurance data inserted successfully!")