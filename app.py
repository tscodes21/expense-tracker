import streamlit as st
import pandas as pd
import os

st.title("Expense Tracker")

FILE_NAME = "expenses.csv"

if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["Date", "Description", "Category", "Amount"])
    df.to_csv(FILE_NAME, index=False)

st.subheader("Add a new expense")

with st.form("expense_form"):
    date = st.date_input("Date")
    description = st.text_input("Description")
    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Bills", "Shopping", "Entertainment", "Health", "Other"]
    )
    amount = st.number_input("Amount", min_value=0.0, step=0.01)
    submitted = st.form_submit_button("Add Expense")

    if submitted:
        if description.strip() == "" or amount <= 0:
            st.error("Please enter a description and an amount greater than 0.")
        else:
            new_row = pd.DataFrame(
                [[date, description, category, amount]],
                columns=["Date", "Description", "Category", "Amount"]
            )
            new_row.to_csv(FILE_NAME, mode="a", header=False, index=False)
            st.success("Expense added!")

st.subheader("All Expenses")

df = pd.read_csv(FILE_NAME)

if df.empty:
    st.info("No expenses recorded yet.")
else:
    for index, row in df.iterrows():
        col1, col2, col3, col4, col5 = st.columns([2, 3, 2, 2, 1])
        col1.write(str(row["Date"]))
        col2.write(row["Description"])
        col3.write(row["Category"])
        col4.write(f"₹{row['Amount']:.2f}")
        if col5.button("🗑️", key=f"delete_{index}"):
            df = df.drop(index)
            df.to_csv(FILE_NAME, index=False)
            st.rerun()

    total = df["Amount"].sum()
    st.metric("Total Spent", f"₹{total:,.2f}")
    st.subheader("Spending Analysis")

if not df.empty:
    df["Date"] = pd.to_datetime(df["Date"])

    st.write("**Spending by Category**")
    category_totals = df.groupby("Category")["Amount"].sum()
    st.bar_chart(category_totals)

    st.write("**Spending Over Time**")
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    monthly_totals = df.groupby("Month")["Amount"].sum()
    st.line_chart(monthly_totals)

    st.write("**Quick Stats**")
    top_category = category_totals.idxmax()
    avg_expense = df["Amount"].mean()
    col1, col2 = st.columns(2)
    col1.metric("Top Category", top_category)
    col2.metric("Average Expense", f"₹{avg_expense:.2f}")
   
