import os
import mlflow
import mlflow.sklearn
import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, precision_score,
                             recall_score, f1_score, roc_auc_score,
                             classification_report)
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("Fraud_Detection_Real_Data")

def train_pipeline():
    data_path = os.path.join("data", "creditcard.csv")
    if not os.path.exists(data_path):
        raise FileNotFoundError("Download creditcard.csv from Kaggle and put it in data/ folder")

    print("Loading real credit card fraud dataset...")
    df = pd.read_csv(data_path)
    print(f"Shape: {df.shape}")
    print(f"Fraud cases: {df['Class'].sum()}")

    df = df.drop(columns=['Time'])
    scaler = StandardScaler()
    df['Amount'] = scaler.fit_transform(df[['Amount']])
    X = df.drop(columns=['Class'])
    y = df['Class']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Applying SMOTE...")
    smote = SMOTE(random_state=42)
    X_train_res, y_train_res = smote.fit_resample(X_train, y_train)

    with mlflow.start_run(run_name="RandomForest_RealFraudData"):
        params = {
            "n_estimators": 100,
            "max_depth": 10,
            "random_state": 42,
            "class_weight": "balanced",
            "n_jobs": -1
        }
        mlflow.log_params(params)
        mlflow.log_param("student", "Anas Saleem")
        mlflow.log_param("sap_id", "70150802")
        mlflow.log_param("dataset", "Kaggle_CreditCard_284807_rows")

        print("Training Random Forest...")
        model = RandomForestClassifier(**params)
        model.fit(X_train_res, y_train_res)

        y_pred  = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]

        acc  = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec  = recall_score(y_test, y_pred)
        f1   = f1_score(y_test, y_pred)
        auc  = roc_auc_score(y_test, y_proba)

        mlflow.log_metric("accuracy",  acc)
        mlflow.log_metric("precision", prec)
        mlflow.log_metric("recall",    rec)
        mlflow.log_metric("f1_score",  f1)
        mlflow.log_metric("roc_auc",   auc)

        print(f"\n=== Results ===")
        print(f"Accuracy:  {acc:.4f}")
        print(f"Precision: {prec:.4f}")
        print(f"Recall:    {rec:.4f}")
        print(f"F1:        {f1:.4f}")
        print(f"ROC-AUC:   {auc:.4f}")
        print(classification_report(y_test, y_pred))

        mlflow.sklearn.log_model(model, "random_forest_model")

        os.makedirs("models", exist_ok=True)
        joblib.dump(model,  "models/fraud_model.joblib")
        joblib.dump(scaler, "models/scaler.joblib")
        print("Model saved to models/")

if __name__ == "__main__":
    train_pipeline()
