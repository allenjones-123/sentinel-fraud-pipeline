import streamlit as st
import duckdb
import pandas as pd
import plotly.express as px

# Set up page configurations cleanly
st.set_page_config(page_title="Sentinel Fraud Operations Tower", layout="wide")

st.title("🛡️ Sentinel: Enterprise Fraud Risk & Operations Tower")
st.markdown("Real-time analytical monitoring of serverless rule engines, velocity attacks, and geographic anomalies.")
st.markdown("---")

# Establish a connection directly to our local data warehouse file
@st.cache_data
def load_gold_mart_data():
    # Point exactly to our database file sitting in the root directory
    conn = duckdb.connect("sentinel.db")
    query = "SELECT * FROM mart_fraud_analysis;"
    df = conn.execute(query).df()
    conn.close()
    return df

df = load_gold_mart_data()

# ==========================================
# MATERIALIZING TOP LEVEL EXECUTIVE METRICS
# ==========================================
total_transactions = len(df)
total_volume = df["amount_inr"].sum()
flagged_claims = df[df["is_final_fraud_suspect"] == 1]
total_fraud_incidents = len(flagged_claims)
total_fraud_volume = flagged_claims["amount_inr"].sum()

# Frame metric columns layout
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Throughput Records", f"{total_transactions:,}")
m2.metric("Total Monitored Volume", f"₹{total_volume:,.2f}")
m3.metric("Flagged Fraud Alerts", f"{total_fraud_incidents:,}")
m4.metric("At-Risk Volume Intercepted", f"₹{total_fraud_volume:,.2f}")

st.markdown("---")

# ==========================================
# LAYING OUT GRAPHICAL ANALYTICAL CHARTS
# ==========================================
left_chart, right_chart = st.columns(2)

with left_chart:
    st.subheader("⚠️ Fraud Vector Distribution Analysis")
    anomaly_counts = {
        "Heuristic Edge Flags": df["is_edge_flagged"].sum(),
        "Velocity Exploits": df["is_velocity_anomaly"].sum(),
        "Geographic Violations": df["is_geo_anomaly"].sum()
    }
    anomaly_df = pd.DataFrame(list(anomaly_counts.items()), columns=["Anomaly Type", "Incident Count"])
    fig_bar = px.bar(anomaly_df, x="Anomaly Type", y="Incident Count", color="Anomaly Type",
                     text_auto=True, template="plotly_dark", title="Trigger Count by Security Layer")
    st.plotly_chart(fig_bar, use_container_width=True)

with right_chart:
    st.subheader("💼 High-Risk Merchant Category Monitoring")
    merchant_df = df.groupby("merchant_category").agg(
        total_incidents=("is_final_fraud_suspect", "sum")
    ).reset_index()
    
    fig_pie = px.pie(merchant_df, values="total_incidents", names="merchant_category", 
                     hole=0.4, template="plotly_dark", title="Fraud Incident Distribution across Channels")
    st.plotly_chart(fig_pie, use_container_width=True)

st.markdown("---")

# ==========================================
# REAL-TIME OPERATIONAL INCIDENT QUEUE
# ==========================================
st.subheader("🚨 Live Fraud Operations Incident Escalation Queue")
st.markdown("The following records have been surfaced by the dbt risk engine as critical threats requiring immediate manual review:")

# Filter and structure an interactive datatable queue
escalation_queue = flagged_claims[[
    "transaction_id", "user_id", "transaction_at", "amount_inr", 
    "merchant_category", "terminal_country", "is_velocity_anomaly", "is_geo_anomaly"
]].sort_values(by="transaction_at", ascending=False)

st.dataframe(escalation_queue, use_container_width=True)