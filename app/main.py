import streamlit as st, sys, plotly.express as px
sys.path.append(".")
from src.sql_copilot import english_to_sql, run_sql
st.set_page_config(page_title="FraudForge NexaAI",layout="wide")
st.title("FraudForge NexaAI")
st.caption("MAANG-Level Real-Time Fraud Intelligence + GenAI SQL Copilot | XGBoost | SHAP | FastAPI | Docker")
c1,c2,c3=st.columns(3); c1.metric("Model","XGBoost v2"); c2.metric("Target","ROC-AUC > 0.95"); c3.metric("API","FastAPI /score")
q=st.text_input("Adugu bro: Top 5 products / Fraud transactions / Foreign transactions")
if st.button("Run Copilot"):
    sql=english_to_sql(q); st.code(sql,language="sql"); df=run_sql(sql); st.dataframe(df,use_container_width=True)
    if "product_name" in df: st.plotly_chart(px.bar(df,x="product_name",y="total_sales",title="Total Sales by Product"),use_container_width=True)
