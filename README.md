# 📊 PhonePe Pulse Data Analytics Dashboard

An end-to-end data analytics project built using **Python, SQLite, SQL, Pandas, Matplotlib, Seaborn, and Streamlit** to analyze and visualize PhonePe Pulse transaction, user, and insurance datasets.

The project extracts raw JSON data, stores it in SQLite, performs business case analysis using SQL queries, and presents interactive visualizations, insights, and recommendations through a Streamlit dashboard.

---

# 🚀 Features

✅ Automated data extraction pipeline
✅ SQLite database integration
✅ SQL-based business analytics
✅ Interactive Streamlit dashboard
✅ Dynamic filters and visualizations
✅ Business insights and recommendations
✅ Single-command project execution

---

# 🛠️ Technologies Used

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Core programming language      |
| SQLite     | Database management            |
| SQL        | Business queries and analytics |
| Pandas     | Data analysis and manipulation |
| Matplotlib | Data visualization             |
| Seaborn    | Statistical visualization      |
| Streamlit  | Interactive dashboard          |

---

# 📂 Project Structure

```text
phonepe_project/
│
├── data/
│   ├── aggregated/
│   ├── map/
│   └── top/
│
├── database/
│   └── phonepe.db
│
├── scripts/
│   ├── create_tables.py
│   ├── run_all.py
│   ├── extract_aggregated_transaction.py
│   ├── extract_aggregated_user.py
│   ├── extract_aggregated_insurance.py
│   ├── extract_map_transaction.py
│   ├── extract_map_user.py
│   ├── extract_map_insurance.py
│   ├── extract_top_transaction.py
│   ├── extract_top_user.py
│   ├── extract_top_insurance.py
│   └── business_analysis.py
│
├── dashboard/
│   └── app.py
│
├── requirements.txt
│
├── start_project.py
│
└── README.md
```

---

# 📈 Business Case Studies Implemented

The project analyzes the following business cases:

## 1. Transaction Dynamics Analysis

* Top transaction states
* Year-wise transaction growth

## 2. Device Dominance Analysis

* Top mobile brands
* App engagement by device brands

## 3. Insurance Growth Analysis

* Top insurance states
* Year-wise insurance growth

## 4. User Engagement Analysis

* Registered users by state
* App opens by district

## 5. Transaction Analysis Across States & Districts

* Top states by transaction value
* Top districts by transaction value
* Top pincodes by transaction value

---

# 📊 Dashboard Features

The Streamlit dashboard includes:

✅ Interactive sidebar navigation
✅ Dynamic filters
✅ SQL query display
✅ Data tables
✅ Interactive charts
✅ Key findings
✅ Business recommendations

---

# ⚙️ Installation

## Step 1 — Clone Repository

```bash
git clone <repository-url>
```

---

## Step 2 — Navigate to Project Directory

```bash
cd phonepe_project
```

---

## Step 3 — Install Required Libraries

```bash
pip install -r requirements.txt
```

OR

```bash
pip3 install -r requirements.txt
```

---

# ▶️ Running the Project

## Single Command Execution

Run:

```bash
python start_project.py
```

OR

```bash
python3 start_project.py
```

This command will:

1. Install all required libraries
2. Create SQLite database tables
3. Extract and insert data into database
4. Launch the Streamlit dashboard automatically

---

# 🌐 Streamlit Dashboard

After execution, Streamlit automatically opens in browser:

```text
http://localhost:8501
```

---

# 📌 Requirements

* Python 3.10+
* Internet connection (for package installation)

---

# 📷 Visualizations Used

The dashboard includes:

* Bar Charts
* Line Charts
* Comparative Analysis Charts

---

# 📄 Insights & Recommendations

Each business case includes:

✅ Key findings based on SQL analysis and visualizations
✅ Actionable business recommendations

---

# 🔄 Project Workflow

```text
Raw JSON Data
        ↓
Data Extraction Scripts
        ↓
SQLite Database
        ↓
SQL Queries
        ↓
Pandas DataFrames
        ↓
Matplotlib & Seaborn Charts
        ↓
Streamlit Dashboard
        ↓
Insights & Recommendations
```

---

# ✅ Final Outcome

This project provides:

* End-to-end analytics pipeline
* Business intelligence dashboard
* Interactive visual reporting
* Data-driven insights and recommendations

---

# 👨‍💻 Developed Using

* Python
* SQLite
* SQL
* Pandas
* Matplotlib
* Seaborn
* Streamlit
