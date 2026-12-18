# FraudForge NexaAI - More Than MAANG
MAANG-Level Real-Time Fraud Intelligence + GenAI SQL Copilot | XGBoost, SHAP, FastAPI, Streamlit, Docker
## Master Commands
pip install -r requirements.txt
python src/make_data.py
python src/fraud.py
python src/sql_copilot.py
streamlit run app/main.py
uvicorn api.main:app --reload --port 8000
## Changing Points
- Table: src/sql_copilot.py MASTER_SQL
- Target: src/fraud.py TARGET
- Model: src/fraud.py XGBClassifier
