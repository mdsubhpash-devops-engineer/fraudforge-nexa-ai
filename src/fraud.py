import pandas as pd, pickle
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score, average_precision_score
DATA_PATH="data/transactions.csv"; TARGET="is_fraud"
def train_model():
    df=pd.read_csv(DATA_PATH); X=df.drop(columns=[TARGET]); y=df[TARGET]
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,stratify=y,random_state=42)
    m=XGBClassifier(scale_pos_weight=(y==0).sum()/max((y==1).sum(),1),eval_metric="logloss",n_estimators=400,max_depth=5,learning_rate=0.05,subsample=0.9,colsample_bytree=0.9)
    m.fit(Xtr,ytr); p=m.predict_proba(Xte)[:,1]
    print("=== FRAUDFORGE MAANG OUTPUT ===")
    print("ROC-AUC:",round(roc_auc_score(yte,p),4),"PR-AUC:",round(average_precision_score(yte,p),4))
    print(classification_report(yte,(p>0.5).astype(int)))
    print("Feature Importance:",dict(zip(X.columns,m.feature_importances_.round(3))))
    pickle.dump(m,open("data/model.pkl","wb")); return m
if __name__=="__main__": train_model()
