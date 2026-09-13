import streamlit as st
from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================================================
# FORMAT HELPERS
# =========================================================

def format_dataframe(df):

    # Start index from 1
    df.index = range(1, len(df) + 1)

    # Format large numbers with commas
    for column in df.columns:

        if pd.api.types.is_numeric_dtype(df[column]):

            if (
                "amount" in column.lower()
                or "transactions" in column.lower()
                or "users" in column.lower()
                or "opens" in column.lower()
            ):

                if "amount" in column.lower():

                    df[column] = df[column].apply(
                    lambda x: f"₹{x:,.0f}"
                )

                else:
                    df[column] = df[column].apply(
                        lambda x: f"{x:,.0f}"
                    )

    return df

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="PhonePe Business Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# DATABASE CONNECTION
# =========================================================

DB_PATH = Path(__file__).resolve().parent.parent / "database" / "phonepe.db"
conn = sqlite3.connect(DB_PATH)

sns.set_style("whitegrid")


# =========================================================
# HELPER FUNCTION
# =========================================================


def run_query(query):
    return pd.read_sql_query(query, conn)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("📌 Navigation")

business_case = st.sidebar.radio(
    "Select Business Case",
    (
        "Transaction Dynamics Analysis",
        "Device Dominance Analysis",
        "Insurance Growth Analysis",
        "User Engagement Analysis",
        "Transaction Analysis Across States & Districts"
    )
)



# =========================================================
# TITLE
# =========================================================

st.title("📊 PhonePe Business Analytics Dashboard")
st.markdown("---")


# =========================================================
# BUSINESS CASE 1
# =========================================================

if business_case == "Transaction Dynamics Analysis":

    st.header("📈 Transaction Dynamics Analysis")

    limit = st.sidebar.slider("Top States Limit", 5, 20, 10)

    # -----------------------------------------------------
    # QUERY 1
    # -----------------------------------------------------

    query1 = f"""
    SELECT
        state,
        SUM(transaction_count) AS total_transactions,
        SUM(transaction_amount) AS total_amount
    FROM aggregated_transaction
    GROUP BY state
    ORDER BY total_amount DESC
    LIMIT {limit};
    """

    df1 = format_dataframe(run_query(query1))
    df1_copy = run_query(query1)

    st.subheader("Top States by Transaction Value")

    with st.expander("View SQL Query"):
        st.code(query1, language="sql")

    st.dataframe(df1, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
        data=df1_copy,
        x="state",
        y="total_amount",
        ax=ax
    )

    plt.xticks(rotation=90)
    plt.title("Top States by Transaction Value")

    st.pyplot(fig)

    top_state = df1.iloc[0]["state"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • {top_state} recorded the highest transaction value, indicating strong digital payment adoption.

    • Transaction activity is concentrated among a few economically advanced states.

    • States with stronger digital infrastructure contribute significantly to overall transaction volume.
    """)

    st.subheader("💡 Recommendations")

    st.write(f"""
    • Expand merchant partnerships and promotional campaigns in {top_state}.

    • Introduce region-specific cashback programs in lower-performing states.

    • Strengthen digital payment awareness initiatives in emerging regions.
    """)


    # -----------------------------------------------------
    # QUERY 2
    # -----------------------------------------------------

    query2 = """
    SELECT
    year,
    SUM(transaction_count) AS total_transactions,
    ROUND(SUM(transaction_amount), 2) AS yearly_transaction_amount,
    ROUND(
        SUM(transaction_amount) / SUM(transaction_count),
        2
    ) AS average_transaction_value
    FROM aggregated_transaction
    GROUP BY year
    ORDER BY year
    """

    df2 = format_dataframe(run_query(query2))
    df2_copy = run_query(query2)

    st.subheader("Year-wise Transaction Growth")

    with st.expander("View SQL Query "):
        st.code(query2, language="sql")

    st.dataframe(df2, use_container_width=True)

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.lineplot(
        data=df2_copy,
        x="year",
        y="yearly_transaction_amount",
        marker="o",
        ax=ax
    )

    plt.title("Year-wise Transaction Growth")

    st.pyplot(fig)

    latest_year = df2.iloc[-1]["year"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • Transaction values have shown steady growth over the years.

    • {latest_year} recorded the highest transaction activity.

    • The upward trend indicates increasing adoption of digital payments.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Expand payment infrastructure to support growing transaction demand.

    • Continue customer retention and loyalty programs.

    • Improve scalability and app performance for increasing user traffic.
    """)


# =========================================================
# BUSINESS CASE 2
# =========================================================

elif business_case == "Device Dominance Analysis":

    st.header("📱 Device Dominance Analysis")

    limit = st.sidebar.slider("Top Brands Limit", 5, 20, 10)

    # -----------------------------------------------------
    # QUERY 1
    # -----------------------------------------------------

    query1 = f"""
    SELECT
        brand,
        SUM(user_count) AS total_users
    FROM aggregated_user
    GROUP BY brand
    ORDER BY total_users DESC
    LIMIT {limit};
    """

    df1 = format_dataframe(run_query(query1))
    df1_copy = run_query(query1)

    st.subheader("Top Mobile Brands")

    with st.expander("View SQL Query"):
        st.code(query1, language="sql")

    st.dataframe(df1, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.pie(
    df1_copy["total_users"],
    labels=df1_copy["brand"],
    autopct='%1.1f%%'
    )

    ax.set_title("Top Mobile Brands by Users")

    st.pyplot(fig)

    top_brand = df1.iloc[0]["brand"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • {top_brand} emerged as the most widely used smartphone brand.

    • Android smartphone brands dominate the PhonePe ecosystem.

    • Budget and mid-range smartphone users contribute heavily to platform engagement.
    """)

    st.subheader("💡 Recommendations")

    st.write(f"""
    • Optimize application performance specifically for {top_brand} devices.

    • Focus Android-first feature development.

    • Collaborate with smartphone manufacturers for promotional partnerships.
    """)


    # -----------------------------------------------------
    # QUERY 2
    # -----------------------------------------------------

    query2 = f"""
    SELECT
        state,
        district,
        year,
        quarter,
        registered_users,
        app_opens
    FROM map_user
    WHERE app_opens > 0
    ORDER BY app_opens DESC
    LIMIT {limit};
    """

    df2 = format_dataframe(run_query(query2))
    df2_copy = run_query(query2)

    st.subheader("App Opens by Region and Time Period")

    with st.expander("View SQL Query"):
        st.code(query2, language="sql")

    st.dataframe(df2, use_container_width=True)

    # -----------------------------
    # STATE-WISE APP OPENS
    # -----------------------------

    state_df = (
    df2_copy.groupby("state")["app_opens"]
    .sum()
    .reset_index()
    .sort_values(by="app_opens", ascending=False)
    )

    state_df = state_df.head(10)

    fig1, ax1 = plt.subplots(figsize=(10, 10))

    ax1.pie(
    state_df["app_opens"],
    labels=state_df["state"],
    autopct='%1.1f%%'
    )

    ax1.set_title("Top 10 States by App Opens")

    st.pyplot(fig1)
    # -----------------------------
    # YEAR-WISE APP OPENS
    # -----------------------------

    year_df = (
        df2_copy.groupby("year")["app_opens"]
        .sum()
        .reset_index()
        .sort_values(by="year")
    )

    fig2, ax2 = plt.subplots(figsize=(10, 5))

    sns.lineplot(
        data=year_df,
        x="year",
        y="app_opens",
        marker="o",
        ax=ax2
    )

    ax2.set_title("Year-wise App Opens Trend")
    ax2.set_xlabel("Year")
    ax2.set_ylabel("Total App Opens")

    st.pyplot(fig2)

    # -----------------------------
    # QUARTER-WISE APP OPENS
    # -----------------------------

    quarter_df = (
        df2_copy.groupby(["year", "quarter"])["app_opens"]
        .sum()
        .reset_index()
    )

    quarter_df["period"] = (
        quarter_df["year"].astype(str)
        + " Q"
        + quarter_df["quarter"].astype(str)
    )

    fig3, ax3 = plt.subplots(figsize=(12, 5))

    sns.lineplot(
        data=quarter_df,
        x="period",
        y="app_opens",
        marker="o",
        ax=ax3
    )

    ax3.set_title("Quarter-wise App Opens Trend")
    ax3.set_xlabel("Time Period")
    ax3.set_ylabel("Total App Opens")

    plt.xticks(rotation=45)

    st.pyplot(fig3)

    # -----------------------------
    # INSIGHTS
    # -----------------------------

    top_state = state_df.iloc[0]["state"]
    top_state_opens = state_df.iloc[0]["app_opens"]

    latest_period = quarter_df.iloc[-1]["period"]

    st.markdown(f"""
    ### Key Insights

    - **{top_state}** recorded the highest number of app opens.
    - User engagement shows clear variation across regions.
    - Recent quarters indicate strong digital platform activity.
    - The latest available period in the dataset is **{latest_period}**.
    """)

    st.markdown(f"""
### Recommendations

1. **Focus Marketing on High-Engagement States**
   - Since **{top_state}** shows the highest app engagement, targeted cashback offers,
     loyalty programs, and premium financial services can increase retention further.

2. **Improve Adoption in Low-Engagement Regions**
   - States and districts with lower app opens should receive localized awareness campaigns,
     onboarding assistance, and referral incentives.

3. **Optimize Infrastructure During Peak Periods**
   - Quarterly spikes in app opens indicate periods of high platform activity.
     Backend systems and customer support should be scaled during these periods.

4. **Introduce Region-Specific Financial Products**
   - User engagement trends can help identify regions where insurance, investments,
     or merchant services can be promoted more aggressively.

5. **Enhance User Retention Strategies**
   - Frequent app opens suggest active users. Personalized notifications,
     rewards, and seamless UX improvements can further improve retention.

6. **Monitor District-Level Engagement**
   - District-wise engagement analysis can help identify emerging digital markets
     and support geographically targeted business expansion.

7. **Leverage Data-Driven Decision Making**
   - Continuous monitoring of app opens, transaction trends, and user growth
     can support strategic planning and product optimization.
""")


# =========================================================
# BUSINESS CASE 3
# =========================================================

elif business_case == "Insurance Growth Analysis":

    st.header("🛡️ Insurance Growth Analysis")

    limit = st.sidebar.slider("Top States Limit", 5, 20, 10)

    # -----------------------------------------------------
    # QUERY 1
    # -----------------------------------------------------

    query1 = f"""
    SELECT
    state,
    SUM(insurance_count) AS total_insurance_transactions,
    ROUND(SUM(insurance_amount), 2) AS total_insurance_amount,
    ROUND(
        SUM(insurance_amount) / SUM(insurance_count),
        2
    ) AS average_insurance_value
    FROM aggregated_insurance
    GROUP BY state
    ORDER BY total_insurance_amount DESC
    LIMIT {limit};
    """

    df1 = format_dataframe(run_query(query1))
    df1_copy = run_query(query1)

    st.subheader("Top States by Insurance Value")

    with st.expander("View SQL Query"):
        st.code(query1, language="sql")

    st.dataframe(df1, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
        data=df1_copy,
        x="state",
        y="total_insurance_amount",
        ax=ax
    )

    plt.xticks(rotation=90)

    st.pyplot(fig)

    top_state = df1.iloc[0]["state"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • {top_state} recorded the highest insurance transaction value.

    • Insurance adoption is stronger in digitally mature regions.

    • Certain states contribute disproportionately to total insurance revenue.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Increase insurance awareness campaigns in lower-performing states.

    • Expand partnerships with insurance providers.

    • Simplify policy onboarding and claim processes.
    """)


    # -----------------------------------------------------
    # QUERY 2
    # -----------------------------------------------------

    query2 = """
    SELECT
    year,
    SUM(insurance_count) AS total_insurance_transactions,
    ROUND(SUM(insurance_amount), 2) AS yearly_insurance_amount,
    ROUND(
        SUM(insurance_amount) / SUM(insurance_count),
        2
    ) AS average_insurance_value
    FROM aggregated_insurance
    GROUP BY year
    ORDER BY year;
    """

    df2 = format_dataframe(run_query(query2))
    df2_copy = run_query(query2)

    st.subheader("Year-wise Insurance Growth")

    with st.expander("View SQL Query"):
        st.code(query2, language="sql")

    st.dataframe(df2, use_container_width=True)

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.lineplot(
        data=df2_copy,
        x="year",
        y="yearly_insurance_amount",
        marker="o",
        ax=ax
    )

    st.pyplot(fig)

    latest_year = df2.iloc[-1]["year"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • Insurance transaction volume has increased consistently over the years.

    • {latest_year} recorded the strongest insurance growth trend.

    • Users are increasingly adopting digital insurance services.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Expand insurance product categories and offerings.

    • Improve customer education regarding digital insurance benefits.

    • Focus campaigns on underpenetrated markets.
    """)


# =========================================================
# BUSINESS CASE 4
# =========================================================

elif business_case == "User Engagement Analysis":

    st.header("👥 User Engagement Analysis")

    limit = st.sidebar.slider("Top Results Limit", 5, 20, 10)

    # -----------------------------------------------------
    # QUERY 1
    # -----------------------------------------------------

    query1 = f"""
    SELECT
    state,
    SUM(registered_users) AS total_registered_users,
    SUM(app_opens) AS total_app_opens,
    ROUND(
        SUM(app_opens) * 1.0 / SUM(registered_users),
        2
    ) AS app_open_per_user_ratio
    FROM map_user
    GROUP BY state
    ORDER BY total_registered_users DESC
    LIMIT {limit};
    """

    df1 = format_dataframe(run_query(query1))
    df1_copy = run_query(query1)

    st.subheader("Top States by Registered Users")

    with st.expander("View SQL Query"):
        st.code(query1, language="sql")

    st.dataframe(df1, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
        data=df1_copy,
        x="state",
        y="total_registered_users",
        ax=ax
    )

    plt.xticks(rotation=90)

    st.pyplot(fig)

    top_state = df1.iloc[0]["state"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • {top_state} has the highest number of registered users.

    • User registrations are concentrated in digitally advanced states.

    • Higher registration levels indicate growing customer trust.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Expand onboarding campaigns in lower-performing states.

    • Improve referral and loyalty programs.

    • Focus retention strategies on highly active regions.
    """)


    # -----------------------------------------------------
    # QUERY 2
    # -----------------------------------------------------

    query2 = f"""
    SELECT
    district,
    SUM(registered_users) AS total_registered_users,
    SUM(app_opens) AS total_app_opens,
    ROUND(
        SUM(app_opens) * 1.0 / SUM(registered_users),
        2
    ) AS app_open_per_user_ratio
    FROM map_user
    GROUP BY district
    ORDER BY total_app_opens DESC
    LIMIT {limit};
    """

    df2 = format_dataframe(run_query(query2))
    df2_copy = run_query(query2)

    st.subheader("Top Districts by App Opens")

    with st.expander("View SQL Query"):
        st.code(query2, language="sql")

    st.dataframe(df2, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
        data=df2_copy,
        x="district",
        y="total_app_opens",
        ax=ax
    )

    plt.xticks(rotation=90)

    st.pyplot(fig)

    top_district = df2.iloc[0]["district"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • {top_district} recorded the highest app engagement.

    • Urban districts show significantly higher digital activity.

    • Frequent app usage indicates strong customer retention.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Increase localized marketing campaigns.

    • Improve app accessibility in rural regions.

    • Introduce district-specific promotional offers.
    """)


# =========================================================
# BUSINESS CASE 5
# =========================================================

elif business_case == "Transaction Analysis Across States & Districts":

    st.header("🌍 Transaction Analysis Across States & Districts")

    limit = st.sidebar.slider("Top Results Limit", 5, 20, 10)


    # -----------------------------------------------------
    # QUERY 1
    # -----------------------------------------------------

    query1 = f"""
    SELECT
        state,
        SUM(transaction_count) AS total_transactions,
        SUM(transaction_amount) AS total_amount
    FROM top_transaction
    GROUP BY state
    ORDER BY total_amount DESC
    LIMIT {limit};
    """

    df1 = format_dataframe(run_query(query1))
    df1_copy = run_query(query1)
    st.subheader("Top States by Transaction Value")

    with st.expander("View SQL Query"):
        st.code(query1, language="sql")

    st.dataframe(df1, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.pie(
    df1_copy["total_amount"],
    labels=df1_copy["state"],
    autopct='%1.1f%%'
    )

    ax.set_title("State-wise Total Transaction Amount")

    st.pyplot(fig)

    top_state = df1.iloc[0]["state"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • {top_state} recorded the highest transaction contribution.

    • Transaction activity is concentrated in economically developed regions.

    • States with better digital infrastructure show stronger adoption.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Strengthen merchant acquisition strategies in top-performing states.

    • Expand awareness initiatives in low-performing regions.

    • Improve regional financial service accessibility.
    """)


    # -----------------------------------------------------
    # QUERY 2
    # -----------------------------------------------------

    query2 = f"""
    SELECT
        district,
        SUM(transaction_count) AS total_transactions,
        SUM(transaction_amount) AS total_amount
    FROM top_transaction
    GROUP BY district
    ORDER BY total_amount DESC
    LIMIT {limit};
    """

    df2 = format_dataframe(run_query(query2))
    df2_copy = run_query(query2)

    st.subheader("Top Districts by Transaction Value")

    with st.expander("View SQL Query"):
        st.code(query2, language="sql")

    st.dataframe(df2, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.pie(
    df2_copy["total_amount"],
    labels=df2_copy["district"],
    autopct='%1.1f%%'
    )

    ax.set_title("District-wise Total Transaction Amount")


    st.pyplot(fig)

    top_district = df2.iloc[0]["district"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • {top_district} emerged as the top-performing district.

    • Urban economic centers dominate transaction activity.

    • District-level analysis reveals concentrated digital payment ecosystems.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Replicate successful engagement strategies in emerging districts.

    • Increase merchant onboarding efforts.

    • Strengthen customer support and regional marketing initiatives.
    """)


    # -----------------------------------------------------
    # QUERY 3
    # -----------------------------------------------------

    query3 = f"""
    SELECT
        pincode,
        SUM(transaction_count) AS total_transactions,
        SUM(transaction_amount) AS total_amount
    FROM top_transaction
    GROUP BY pincode
    ORDER BY total_amount DESC
    LIMIT {limit};
    """

    df3 = format_dataframe(run_query(query3))
    df3_copy = run_query(query3)

    st.subheader("Top Pincodes by Transaction Value")

    with st.expander("View SQL Query"):
        st.code(query3, language="sql")

    st.dataframe(df3, use_container_width=True)

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
        data=df3_copy,
        x="pincode",
        y="total_amount",
        ax=ax
    )

    plt.xticks(rotation=45)

    st.pyplot(fig)

    top_pincode = df3.iloc[0]["pincode"]

    st.subheader("🔍 Key Findings")

    st.write(f"""
    • Pincode {top_pincode} recorded the highest transaction value.

    • High-performing pincodes represent localized digital activity clusters.

    • Pincode-level analysis highlights micro-market opportunities.
    """)

    st.subheader("💡 Recommendations")

    st.write("""
    • Launch hyperlocal promotional campaigns.

    • Expand merchant and financial service coverage.

    • Use pincode-level analytics to identify future expansion opportunities.
    """)


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")
st.markdown("### ✅ PhonePe Pulse Data Analytics Project")
st.markdown("Built using SQL • Pandas • Matplotlib • Seaborn • Streamlit")

conn.close()
