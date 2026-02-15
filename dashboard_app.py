import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page config
st.set_page_config(page_title="Revenue Intelligence Dashboard", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('train.csv')
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')
    return df

df = load_data()

# Title
st.title("Revenue Intelligence Dashboard")
st.markdown("*Real-time sales analytics for data-driven decisions*")

# KPIs
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${df['Sales'].sum():,.0f}")
col2.metric("Total Orders", f"{len(df):,}")
col3.metric("Avg Order Value", f"${df['Sales'].mean():.2f}")
col4.metric("Unique Customers", f"{df['Customer ID'].nunique():,}")

# Charts
st.markdown("---")
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Sales by Category")
    cat_sales = df.groupby('Category')['Sales'].sum().reset_index()
    fig = px.pie(cat_sales, values='Sales', names='Category', 
                 color_discrete_sequence=['#ff9999', '#66b3ff', '#99ff99'])
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.subheader("Sales by Segment")
    seg_sales = df.groupby('Segment')['Sales'].sum().reset_index()
    fig = px.bar(seg_sales, x='Segment', y='Sales', 
                 color='Segment', color_discrete_sequence=['#ffcc99', '#ff99cc', '#99ccff'])
    st.plotly_chart(fig, use_container_width=True)

# Data table
st.markdown("---")
st.subheader("Raw Data")
st.dataframe(df.head(100))

# Download button
csv = df.to_csv(index=False).encode('utf-8')
st.download_button("Download Data", csv, "sales_data.csv", "text/csv")
