import subprocess
import sys

scripts = [

    # Create tables
    "create_tables.py",
    "create_country_tables.py",

    # Aggregated
    "extract_aggregated_user.py",
    "extract_aggregated_transaction.py",
    "extract_aggregated_insurance.py",

    # Map
    "extract_map_user.py",
    "extract_map_transaction.py",
    "extract_map_insurance.py",

    # Top
    "extract_top_user.py",
    "extract_top_transaction.py",
    "extract_top_insurance.py",

    # Country level aggregated
    "extract_country_level_data.py"
]

for script in scripts:

    print(f"\nRunning {script}...\n")

    result = subprocess.run(
        [sys.executable, script],
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.stderr:
        print("Errors:")
        print(result.stderr)

print("\nAll extraction scripts completed!")