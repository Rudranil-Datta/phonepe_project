import os
import json
import sqlite3

# Database connection
conn = sqlite3.connect("../database/phonepe.db")

cursor = conn.cursor()

# ==================================================
# COUNTRY AGGREGATED USER
# ==================================================

print("Extracting country aggregated user data...")

user_path = "../data/aggregated/user/country/india"

for year in sorted(os.listdir(user_path)):

    if year == "state":
        continue

    year_path = os.path.join(user_path, year)

    if not os.path.isdir(year_path):
        continue

    for file in sorted(os.listdir(year_path)):

        if file.endswith(".json"):

            quarter = file.replace(".json", "")

            json_path = os.path.join(year_path, file)

            try:

                with open(json_path, "r") as f:
                    data = json.load(f)

                users = data["data"].get("usersByDevice")

                if users:

                    for item in users:

                        cursor.execute("""
                        INSERT INTO country_aggregated_user(
                            year,
                            quarter,
                            brand,
                            user_count,
                            percentage
                        )
                        VALUES (?, ?, ?, ?, ?)
                        """, (
                            int(year),
                            int(quarter),
                            item.get("brand"),
                            item.get("count"),
                            item.get("percentage")
                        ))

            except Exception as e:
                print(f"Error processing {json_path}")
                print(e)

# ==================================================
# COUNTRY AGGREGATED TRANSACTION
# ==================================================

print("Extracting country aggregated transaction data...")

transaction_path = "../data/aggregated/transaction/country/india"

for year in sorted(os.listdir(transaction_path)):

    if year == "state":
        continue

    year_path = os.path.join(transaction_path, year)

    if not os.path.isdir(year_path):
        continue

    for file in sorted(os.listdir(year_path)):

        if file.endswith(".json"):

            quarter = file.replace(".json", "")

            json_path = os.path.join(year_path, file)

            try:

                with open(json_path, "r") as f:
                    data = json.load(f)

                transactions = data["data"].get("transactionData")

                if transactions:

                    for item in transactions:

                        payment_data = item.get("paymentInstruments")

                        if payment_data:

                            for payment in payment_data:

                                cursor.execute("""
                                INSERT INTO country_aggregated_transaction(
                                    year,
                                    quarter,
                                    transaction_type,
                                    transaction_count,
                                    transaction_amount
                                )
                                VALUES (?, ?, ?, ?, ?)
                                """, (
                                    int(year),
                                    int(quarter),
                                    item.get("name"),
                                    payment.get("count"),
                                    payment.get("amount")
                                ))

            except Exception as e:
                print(f"Error processing {json_path}")
                print(e)

# ==================================================
# COUNTRY AGGREGATED INSURANCE
# ==================================================

print("Extracting country aggregated insurance data...")

insurance_path = "../data/aggregated/insurance/country/india"

for year in sorted(os.listdir(insurance_path)):

    if year == "state":
        continue

    year_path = os.path.join(insurance_path, year)

    if not os.path.isdir(year_path):
        continue

    for file in sorted(os.listdir(year_path)):

        if file.endswith(".json"):

            quarter = file.replace(".json", "")

            json_path = os.path.join(year_path, file)

            try:

                with open(json_path, "r") as f:
                    data = json.load(f)

                transactions = data["data"].get("transactionData")

                if transactions:

                    for item in transactions:

                        payment_data = item.get("paymentInstruments")

                        if payment_data:

                            for payment in payment_data:

                                cursor.execute("""
                                INSERT INTO country_aggregated_insurance(
                                    year,
                                    quarter,
                                    insurance_type,
                                    insurance_count,
                                    insurance_amount
                                )
                                VALUES (?, ?, ?, ?, ?)
                                """, (
                                    int(year),
                                    int(quarter),
                                    item.get("name"),
                                    payment.get("count"),
                                    payment.get("amount")
                                ))

            except Exception as e:
                print(f"Error processing {json_path}")
                print(e)

conn.commit()
conn.close()

print("\\nCountry-level data extraction completed successfully!")