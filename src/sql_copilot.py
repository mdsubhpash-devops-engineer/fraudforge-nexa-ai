import sqlite3, pandas as pd
DB_PATH="data/finance.db"
MASTER_SQL="SELECT product_name,SUM(sales) AS total_sales FROM sales_table WHERE order_date>='2025-01-01' GROUP BY product_name ORDER BY total_sales DESC LIMIT 5;"
def english_to_sql(q):
    q=q.lower()
    if "fraud" in q: return "SELECT * FROM transactions WHERE is_fraud=1 ORDER BY amount DESC LIMIT 10;"
    if "foreign" in q: return "SELECT * FROM transactions WHERE is_foreign=1 ORDER BY amount DESC LIMIT 10;"
    return MASTER_SQL
def run_sql(sql):
    conn=sqlite3.connect(DB_PATH); df=pd.read_sql(sql,conn); conn.close(); return df
if __name__=="__main__":
    print("=== SQL COPILOT OUTPUT ==="); print(MASTER_SQL); print(run_sql(MASTER_SQL).to_string(index=False))
