import streamlit as st
import pandas as pd
from src.reconciler import Reconciler

st.set_page_config(page_title="AI Reconciliation Dashboard", layout="wide")

st.title("💳 AI Reconciliation Dashboard")

st.write("Upload your transaction and settlement files to detect mismatches.")

# File upload
transactions_file = st.file_uploader("Upload Transactions CSV", type=["csv"])
settlements_file = st.file_uploader("Upload Settlements CSV", type=["csv"])

if transactions_file and settlements_file:
    transactions = pd.read_csv(transactions_file)
    settlements = pd.read_csv(settlements_file)

    st.success("Files uploaded successfully!")

    if st.button("Run Reconciliation"):

        reconciler = Reconciler(transactions, settlements)

        st.subheader("📌 Missing Settlements")
        st.dataframe(reconciler.find_missing_settlements())

        st.subheader("📌 Duplicate Entries")
        st.dataframe(reconciler.find_duplicates())

        st.subheader("📌 Rounding Issues")
        st.dataframe(reconciler.find_rounding_issues())

        st.subheader("📌 Cross-Month Settlements")
        st.dataframe(reconciler.find_cross_month())

        st.subheader("📌 Invalid Refunds")
        st.dataframe(reconciler.find_invalid_refunds())