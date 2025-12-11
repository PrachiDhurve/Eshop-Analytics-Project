import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))


# src/app.py
import streamlit as st
import pandas as pd
from src.queries import customers_revenue, product_performance, daily_revenue
import plotly.express as px

st.set_page_config(page_title="Eshop Analytics", layout="wide")
st.title("Eshop — Mini Analytics Dashboard")

# KPIs
pr = product_performance()
cr = customers_revenue()
dr = daily_revenue()

col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", int(cr['customer_id'].nunique()))
col2.metric("Total Products", int(pr['id'].nunique()))
col3.metric("Total Revenue", f"₹{pr['total_revenue'].sum():.2f}")

st.header("Top products")
fig_p = px.bar(pr.head(10), x='name', y='total_revenue', title="Top Products by Revenue")
st.plotly_chart(fig_p, use_container_width=True)

st.header("Top customers")
fig_c = px.bar(cr.head(10), x='name', y='revenue', title="Top Customers by Revenue")
st.plotly_chart(fig_c, use_container_width=True)

st.header("Revenue over time")
fig_d = px.line(dr, x='order_day', y='daily_revenue', title="Daily Revenue")
st.plotly_chart(fig_d, use_container_width=True)

st.markdown("### Raw Tables")
with st.expander("Show product performance"):
    st.dataframe(pr)
with st.expander("Show customers revenue"):
    st.dataframe(cr)
