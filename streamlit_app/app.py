import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(page_title="InsightIQ Dashboard", layout="wide")

st.title("📊 InsightIQ - Sales Analytics Dashboard")

# Load data
df = pd.read_csv("data/cleaned/cleaned_superstore.csv")

# KPIs
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${df['sales'].sum():,.2f}")
col2.metric("Total Profit", f"${df['profit'].sum():,.2f}")
col3.metric("Total Orders", len(df))

st.divider()

# Sales by Category
st.subheader("Sales by Category")

sales = df.groupby("category")["sales"].sum()

fig, ax = plt.subplots(figsize=(6,4))
sales.plot(kind="bar", ax=ax)
ax.set_ylabel("Sales")
st.pyplot(fig)

# Profit by Category
st.subheader("Profit by Category")

profit = df.groupby("category")["profit"].sum()

fig2, ax2 = plt.subplots(figsize=(6,4))
profit.plot(kind="bar", ax=ax2)
ax2.set_ylabel("Profit")
st.pyplot(fig2)

# Top Products
st.subheader("Top 10 Products by Sales")

top_products = df.groupby("product_name")["sales"].sum().sort_values(ascending=False).head(10)

st.dataframe(top_products)

# Top Customers
st.subheader("Top 10 Customers by Sales")

top_customers = df.groupby("customer_name")["sales"].sum().sort_values(ascending=False).head(10)

st.dataframe(top_customers)