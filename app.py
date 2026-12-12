import streamlit as st
import pandas as pd
import os
import csv
from sklearn.ensemble import IsolationForest

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Beldex Transaction & Analytics System",
    page_icon="💰",
    layout="wide"
)

# =========================================================
# COLORFUL DESIGN
# =========================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #eef5ff, #f8f0ff);
}

h1 {
    color: #173b7a;
    font-weight: 700;
}

h2 {
    color: #2457a6;
}

h3 {
    color: #4b2e83;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #ffffff, #eaf2ff);
    border: 1px solid #c9dcff;
    padding: 18px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
}

[data-testid="stMetricLabel"] {
    color: #4b6285;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #173b7a;
    font-weight: 700;
}

.stButton > button {
    background: linear-gradient(90deg, #246bfd, #7b3ff2);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #173b7a, #4b2e83);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

.stAlert {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA FILE
# =========================================================

DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "beldex_data.csv")

os.makedirs(DATA_FOLDER, exist_ok=True)

COLUMNS = [
    "Transaction_ID",
    "Date",
    "Type",
    "Amount_BDX",
    "Fee_BDX",
    "Reward_BDX"
]


# =========================================================
# CREATE CLEAN DATASET IF FILE DOES NOT EXIST
# =========================================================

if not os.path.exists(DATA_FILE):

    sample_data = pd.DataFrame([
        ["BDX001", "2026-08-01", "Investment", 1000, 0.10, 15],
        ["BDX002", "2026-08-03", "Reward", 250, 0.05, 8],
        ["BDX003", "2026-08-05", "Investment", 1500, 0.12, 20],
        ["BDX004", "2026-08-07", "Transfer", 500, 0.08, 0],
        ["BDX005", "2026-08-10", "Reward", 300, 0.06, 10]
    ], columns=COLUMNS)

    sample_data.to_csv(DATA_FILE, index=False)


# =========================================================
# SAFE DATA LOADING
# =========================================================

def load_data():

    try:

        # Try normal CSV reading first
        df = pd.read_csv(DATA_FILE)

        # If CSV has the required columns
        if all(column in df.columns for column in COLUMNS):
            df = df[COLUMNS]

        else:
            # Convert existing data safely
            df = pd.read_csv(
                DATA_FILE,
                header=None,
                names=COLUMNS,
                usecols=range(6),
                engine="python",
                skiprows=1
            )

    except Exception:

        # If CSV has malformed rows, read it safely
        rows = []

        with open(
            DATA_FILE,
            "r",
            encoding="utf-8",
            errors="ignore",
            newline=""
        ) as file:

            reader = csv.reader(file)

            for row in reader:

                if len(row) >= 6:

                    rows.append(row[:6])

        if rows:

            df = pd.DataFrame(
                rows,
                columns=COLUMNS
            )

        else:

            df = pd.DataFrame(columns=COLUMNS)

    # Convert numeric columns

    df["Amount_BDX"] = pd.to_numeric(
        df["Amount_BDX"],
        errors="coerce"
    ).fillna(0)

    df["Fee_BDX"] = pd.to_numeric(
        df["Fee_BDX"],
        errors="coerce"
    ).fillna(0)

    df["Reward_BDX"] = pd.to_numeric(
        df["Reward_BDX"],
        errors="coerce"
    ).fillna(0)

    return df


df = load_data()


# =========================================================
# LOGIN PAGE
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.markdown(
        """
        <div style="
            text-align:center;
            padding:30px;
        ">
            <h1>💰 Beldex Transaction System</h1>
            <p style="font-size:18px;">
                Secure Login Portal
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.subheader("🔐 Login")

        username = st.text_input(
            "👤 User ID",
            placeholder="Enter your User ID"
        )

        password = st.text_input(
            "🔑 Password",
            type="password",
            placeholder="Enter your Password"
        )

        if st.button(
            "Login",
            use_container_width=True
        ):

            # Login credentials are checked here
            if username == "admin" and password == "123456":

                st.session_state.logged_in = True
                st.success("Login successful!")
                st.rerun()

            else:

                st.error(
                    "Invalid User ID or Password"
                )

    st.stop()

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("💰 BELDEX")

st.sidebar.write(
    "Transaction & Analytics System"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "📌 Select Module",
    [
        "Dashboard",
        "Transactions",
        "Investment & Rewards",
        "Machine Learning",
        "About Project"
    ]
)

st.sidebar.divider()

if st.sidebar.button("🚪 Logout"):

    st.session_state.logged_in = False

    st.rerun()


# =========================================================
# DASHBOARD
# =========================================================

if page == "Dashboard":

    st.title(
        "💰 Beldex Transaction & Analytics System"
    )

    st.write(
        "Monitor Beldex transactions and analyze "
        "investment and reward performance."
    )

    st.divider()

    # Calculate values

    total_transactions = len(df)

    total_amount = df["Amount_BDX"].sum()

    total_rewards = df["Reward_BDX"].sum()

    total_fees = df["Fee_BDX"].sum()

    # Metric cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "📋 Transactions",
        total_transactions
    )

    col2.metric(
        "💰 Total Amount",
        f"{total_amount:,.2f} BDX"
    )

    col3.metric(
        "🎁 Total Rewards",
        f"{total_rewards:,.2f} BDX"
    )

    col4.metric(
        "💸 Total Fees",
        f"{total_fees:,.2f} BDX"
    )

    st.divider()

    # Transaction trend

    st.subheader(
        "📈 Transaction Trend"
    )

    if len(df) > 0:

        trend = df.groupby(
            "Date"
        )["Amount_BDX"].sum()

        st.line_chart(trend)

    # Recent transactions

    st.subheader(
        "📋 Recent Transactions"
    )

    st.dataframe(
        df.tail(10),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Current prototype uses stored transaction data. "
        "Real-time Beldex blockchain data integration "
        "can be connected as the next implementation stage."
    )


# =========================================================
# TRANSACTIONS
# =========================================================

elif page == "Transactions":

    st.title("💳 Beldex Transactions")

    st.subheader(
        "Transaction History"
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader(
        "➕ Add New Transaction"
    )

    with st.form("transaction_form"):

        col1, col2 = st.columns(2)

        with col1:

            transaction_id = st.text_input(
                "Transaction ID",
                value=f"BDX{len(df) + 1:03d}"
            )

            transaction_type = st.selectbox(
                "Transaction Type",
                [
                    "Investment",
                    "Reward",
                    "Transfer",
                    "Withdrawal"
                ]
            )

            amount = st.number_input(
                "Amount (BDX)",
                min_value=0.0,
                value=100.0
            )

        with col2:

            date = st.date_input(
                "Transaction Date"
            )

            fee = st.number_input(
                "Transaction Fee (BDX)",
                min_value=0.0,
                value=0.01
            )

            reward = st.number_input(
                "Reward (BDX)",
                min_value=0.0,
                value=0.0
            )

        submit = st.form_submit_button(
            "➕ Add Transaction",
            use_container_width=True
        )

        if submit:

            new_transaction = pd.DataFrame(
                [{
                    "Transaction_ID": transaction_id,
                    "Date": str(date),
                    "Type": transaction_type,
                    "Amount_BDX": amount,
                    "Fee_BDX": fee,
                    "Reward_BDX": reward
                }]
            )

            new_transaction.to_csv(
                DATA_FILE,
                mode="a",
                header=False,
                index=False
            )

            st.success(
                "✅ Transaction added successfully!"
            )

            st.rerun()


# =========================================================
# INVESTMENT & REWARDS
# =========================================================

elif page == "Investment & Rewards":

    st.title(
        "💰 Investment & Reward Analytics"
    )

    investment_data = df[
        df["Type"].astype(str).str.lower()
        == "investment"
    ]

    investment_total = (
        investment_data["Amount_BDX"].sum()
    )

    reward_total = (
        df["Reward_BDX"].sum()
    )

    reward_percentage = 0

    if investment_total > 0:

        reward_percentage = (
            reward_total /
            investment_total
        ) * 100

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "💰 Total Investment",
        f"{investment_total:,.2f} BDX"
    )

    col2.metric(
        "🎁 Total Reward",
        f"{reward_total:,.2f} BDX"
    )

    col3.metric(
        "📊 Reward Percentage",
        f"{reward_percentage:.2f}%"
    )

    st.divider()

    st.subheader(
        "📈 Investment Trend"
    )

    if len(investment_data) > 0:

        investment_chart = (
            investment_data
            .groupby("Date")["Amount_BDX"]
            .sum()
        )

        st.bar_chart(
            investment_chart
        )

    else:

        st.warning(
            "No investment transactions found."
        )

    st.subheader(
        "🎁 Reward Trend"
    )

    reward_chart = (
        df.groupby("Date")["Reward_BDX"]
        .sum()
    )

    st.line_chart(
        reward_chart
    )


# =========================================================
# MACHINE LEARNING
# =========================================================

elif page == "Machine Learning":

    st.title(
        "🤖 Machine Learning & Anomaly Detection"
    )

    st.write(
        "Isolation Forest is used to identify "
        "potentially unusual transaction patterns."
    )

    ml_data = df[
        [
            "Amount_BDX",
            "Fee_BDX",
            "Reward_BDX"
        ]
    ].copy()

    if len(ml_data) >= 5:

        model = IsolationForest(
            contamination=0.20,
            random_state=42
        )

        predictions = model.fit_predict(
            ml_data
        )

        result = df.copy()

        result["Anomaly_Result"] = predictions

        result["Status"] = result[
            "Anomaly_Result"
        ].apply(
            lambda x:
            "⚠️ Potential Anomaly"
            if x == -1
            else "✅ Normal"
        )

        st.subheader(
            "🔎 Anomaly Detection Results"
        )

        st.dataframe(
            result[
                [
                    "Transaction_ID",
                    "Date",
                    "Amount_BDX",
                    "Fee_BDX",
                    "Reward_BDX",
                    "Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        anomaly_count = (
            result["Anomaly_Result"] == -1
        ).sum()

        col1, col2 = st.columns(2)

        col1.metric(
            "Transactions Analysed",
            len(result)
        )

        col2.metric(
            "Potential Anomalies",
            anomaly_count
        )

    else:

        st.warning(
            "At least 5 transactions are required "
            "for anomaly detection."
        )


# =========================================================
# ABOUT PROJECT
# =========================================================

elif page == "About Project":

    st.title(
        "📘 About the Project"
    )

    st.write(
        """
        The Beldex Transaction and Analytics System is a
        web-based application designed to manage and analyze
        Beldex transaction information.

        The system provides transaction monitoring,
        investment analysis, reward analysis, visualization,
        and machine learning-based anomaly detection.

        The application is developed using Python and
        Streamlit. Pandas is used for data processing and
        Scikit-learn is used for machine learning.
        """
    )

    st.subheader(
        "🛠️ Technology Stack"
    )

    st.write("🐍 Python")
    st.write("🎨 Streamlit")
    st.write("📊 Pandas")
    st.write("🔢 NumPy")
    st.write("🤖 Scikit-learn")
    st.write("⛓️ Blockchain Transaction Data")
    st.write("📁 CSV / Database Storage")