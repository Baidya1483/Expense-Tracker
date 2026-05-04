import streamlit as st
import pandas as pd
import sqlite3

st.title("💸 Personal Expense Tracker")

# Simple Entry Form
with st.form("entry_form"):
    date = st.date_input("Date")
    desc = st.text_input("Description")
    amt = st.number_input("Amount", min_value=0.0)
    cat = st.selectbox("Category", ["Food", "Transport", "Rent", "Shopping", "Other"])
    submit = st.form_submit_button("Add Expense")

    if submit:
        conn = sqlite3.connect("db/expenses.db")
        conn.execute("INSERT INTO transactions (tx_date, description, amount, category) VALUES (?,?,?,?)", 
                     (str(date), desc, -amt, cat))
        conn.commit()
        st.success("Expense Added!")

# Visualization
conn = sqlite3.connect("db/expenses.db")
df = pd.read_sql_query("SELECT * FROM transactions", conn)
if not df.empty:
    st.bar_chart(df.groupby("category")["amount"].sum().abs())