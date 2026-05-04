import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime

# Page Configuration
st.set_page_config(page_title="Personal Expense Tracker", layout="wide")

# Connect to Database
def get_connection():
    return sqlite3.connect("db/expenses.db", check_same_thread=False)

conn = get_connection()

st.title("💸 Personal Expense Tracker & Analytics")
st.markdown("---")

# --- SIDEBAR: DATA ENTRY ---
st.sidebar.header("Add New Transaction")
with st.sidebar.form("expense_form", clear_on_submit=True):
    date = st.date_input("Date", datetime.now())
    desc = st.text_input("Description (e.g., Grocery, Rent)")
    amt = st.number_input("Amount (₹)", min_value=0.0, step=10.0)
    cat = st.selectbox("Category", ["Food", "Transport", "Rent", "Shopping", "Bills", "Health", "Other"])
    
    submit = st.form_submit_button("Add Expense")
    
    if submit:
        if desc and amt > 0:
            # We store expenses as negative numbers for accounting logic
            conn.execute(
                "INSERT INTO transactions (tx_date, description, amount, category) VALUES (?,?,?,?)",
                (str(date), desc, -amt, cat)
            )
            conn.commit()
            st.sidebar.success("Transaction Saved!")
        else:
            st.sidebar.error("Please provide valid details.")

# --- MAIN DASHBOARD: VISUALIZATION ---
# Load data into Pandas
df = pd.read_sql_query("SELECT * FROM transactions", conn)

if not df.empty:
    # KPI Metrics
    total_spent = abs(df['amount'].sum())
    num_transactions = len(df)
    
    col1, col2 = st.columns(2)
    col1.metric("Total Expenses", f"₹{total_spent:,.2f}")
    col2.metric("Total Transactions", num_transactions)
    
    st.markdown("### Spending Breakdown")
    
    # Category Data for Chart
    category_data = df.groupby("category")["amount"].sum().abs().sort_values(ascending=False)
    
    # Create Columns for Chart and Table
    chart_col, table_col = st.columns([2, 1])
    
    with chart_col:
        st.bar_chart(category_data)
        
    with table_col:
        st.write("Top Categories")
        st.dataframe(category_data, use_container_width=True)
        
    st.markdown("### Transaction History")
    st.dataframe(df.sort_values("tx_date", ascending=False), use_container_width=True)
    
else:
    st.info("Your database is currently empty. Use the sidebar to add your first expense!")
