import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv("C:/Users/User/Desktop/dashbord1/app/shopping_trends1.csv")   # ← استبدل path.csv بمسار ملفك

st.set_page_config(page_title="Clothing Store Dashboard", layout="wide")

st.title(" Clothing store control panel 🛍️")


st.sidebar.header(" filters ⚙️")
gender_filter = st.sidebar.multiselect("Choose gender", options=df['Gender'].unique(), default=df['Gender'].unique())
season_filter = st.sidebar.multiselect("Choose the season", options=df['Season'].unique(), default=df['Season'].unique())
category_filter = st.sidebar.multiselect("choose the category", options=df['Category'].unique(), default=df['Category'].unique())


filtered_df = df[
    (df['Gender'].isin(gender_filter)) &
    (df['Season'].isin(season_filter)) &
    (df['Category'].isin(category_filter))
]


total_sales = filtered_df['Purchase Amount (USD)'].sum()
avg_sales = filtered_df['Purchase Amount (USD)'].mean()
total_customers = filtered_df['Customer ID'].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("total sales💰 ", f"${total_sales:,.0f}")
col2.metric("Average purchases📈 ", f"${avg_sales:,.2f}")
col3.metric("number of customers👥 ", total_customers)

st.markdown("---")


top_products = filtered_df['Item Purchased'].value_counts().head(10).reset_index()
top_products.columns = ['Product', 'Count']
fig1 = px.bar(top_products, x='Product', y='Count', title="Top 10 best selling products📊", color='Count')
st.plotly_chart(fig1, use_container_width=True)


fig2 = px.pie(filtered_df, names='Category', title=' Sales distribution by category🥧', hole=0.4)
st.plotly_chart(fig2, use_container_width=True)


sales_by_season = filtered_df.groupby('Season')['Purchase Amount (USD)'].sum().reset_index()
fig3 = px.line(sales_by_season, x='Season', y='Purchase Amount (USD)', markers=True, title='Sales by season📈')
st.plotly_chart(fig3, use_container_width=True)


fig4 = px.scatter(filtered_df, x='Age', y='Purchase Amount (USD)', color='Gender', title='The relationship between age and purchase amount📍 ')
st.plotly_chart(fig4, use_container_width=True)


num_df = filtered_df.select_dtypes(include=['int64', 'float64'])
if not num_df.empty:
    corr = num_df.corr()
    fig, ax = plt.subplots(figsize=(8,6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', linewidths=0.5, ax=ax)
    st.pyplot(fig)
else:
    st.info("There are not enough digital columns to display the heat map⚠️")

#
st.markdown("---")
st.caption("This board was created using Streamlit and Plotly📊 ")
