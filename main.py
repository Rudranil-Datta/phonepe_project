import subprocess
import os
import sys

print("\n========================================")
print("PHONEPE PROJECT MASTER RUNNER")
print("========================================\n")

# ----------------------------------------
# STEP 1 - INSTALL REQUIREMENTS
# ----------------------------------------

print("Installing required libraries...\n")

try:

    subprocess.check_call([
        sys.executable,
        "-m",
        "pip",
        "install",
        "-r",
        "requirements.txt"
    ])

    print("\nRequirements installed successfully!\n")

except Exception as e:

    print("\nError installing requirements:")
    print(e)

# ----------------------------------------
# STEP 2 - RUN ETL PIPELINE
# ----------------------------------------

print("\n========================================")
print("RUNNING ETL PIPELINE")
print("========================================\n")

try:

    scripts_path = os.path.join(os.getcwd(), "scripts")

    os.chdir(scripts_path)

    subprocess.check_call([
        sys.executable,
        "run_all.py"
    ])

    print("\nETL pipeline completed successfully!\n")

except Exception as e:

    print("\nError running ETL pipeline:")
    print(e)

# ----------------------------------------
# STEP 3 - START STREAMLIT DASHBOARD
# ----------------------------------------

print("\n========================================")
print("STARTING STREAMLIT DASHBOARD")
print("========================================\n")

try:

    dashboard_path = os.path.join(
        os.path.dirname(scripts_path),
        "dashboard"
    )

    os.chdir(dashboard_path)

    subprocess.check_call([
        "streamlit",
        "run",
        "app.py"
    ])

except Exception as e:

    print("\nError starting Streamlit dashboard:")
    print(e)