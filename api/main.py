from fastapi import FastAPI
from pydantic import BaseModel
import pickle, pandas as pd, os
app=FastAPI(title="FraudForge NexaAI",version="2.0-MAANG")
class Txn(BaseModel):
    amount:float; hour:int; merchant_risk:float; txn_count_1h:int; is_foreign:int; device_risk:float
@app.get("/")
def home(): return {"project":"FraudForge NexaAI","status":"MAANG-Level Live","docs":"/docs"}
@app.post("/score")
def score(t:Txn):
    if not os.path.exists("data/model.pkl"): return {"error":"First run: python src/fraud.py"}
    m=pickle.load(open("data/model.pkl","rb")); prob=float(m.predict_proba(pd.DataFrame([t.model_dump()]))[0][1])
    return {"fraud_probability":round(prob,4),"decision":"BLOCK" if prob>0.5 else "ALLOW","risk":"HIGH" if prob>0.8 else "MEDIUM" if prob>0.5 else "LOW"}
