import pandas as pd, numpy as np, sqlite3, os
np.random.seed(42); n=20000
df=pd.DataFrame({"amount":np.random.exponential(2500,n).round(2),"hour":np.random.randint(0,24,n),"merchant_risk":np.random.rand(n).round(2),"txn_count_1h":np.random.poisson(2,n),"is_foreign":np.random.binomial(1,0.05,n),"device_risk":np.random.rand(n).round(2)})
df["is_fraud"]=(((df.amount>8000)&(df.merchant_risk>0.8))|(df.txn_count_1h>8)|((df.is_foreign==1)&(df.device_risk>0.9))).astype(int)
os.makedirs("data",exist_ok=True); df.to_csv("data/transactions.csv",index=False)
sales=pd.DataFrame({"product_name":["UPI","Cards","Loans","Insurance","Wealth"]*40,"sales":np.random.randint(10000,99000,200),"order_date":pd.date_range("2025-01-01",periods=200).astype(str)})
conn=sqlite3.connect("data/finance.db"); df.to_sql("transactions",conn,if_exists="replace",index=False); sales.to_sql("sales_table",conn,if_exists="replace",index=False); conn.close()
print("DATA READY:",df.shape,"Fraud:",int(df.is_fraud.sum()))
