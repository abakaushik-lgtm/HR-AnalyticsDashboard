import os
import pickle
import json
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, roc_curve
)
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

def train_attrition_models(input_path="data/processed/cleaned_hr_dataset.csv", output_dir="models"):
    """
    Trains Logistic Regression, Random Forest, and XGBoost models for employee attrition prediction.
    Saves trained models, feature importances, and evaluation metrics.
    """
    os.makedirs(output_dir, exist_ok=True)
    df = pd.read_csv(input_path)
    
    # Target variable
    y = df["Attrition_Flag"]
    
    # Feature Selection
    feature_cols = [
        "Gender", "Age", "Department", "Designation", "Education", "Experience_Years",
        "Work_Mode", "Salary", "Bonus", "Overtime_Hours", "Training_Hours",
        "Performance_Rating", "Promotion_Status", "Job_Satisfaction",
        "Work_Life_Balance", "Absenteeism_Days", "Leaves_Taken",
        "Recruitment_Source", "Employee_Type", "Engagement_Score"
    ]
    
    X = df[feature_cols]

    # Preprocessing Pipeline
    num_features = [
        "Age", "Experience_Years", "Salary", "Bonus", "Overtime_Hours",
        "Training_Hours", "Performance_Rating", "Job_Satisfaction",
        "Work_Life_Balance", "Absenteeism_Days", "Leaves_Taken", "Engagement_Score"
    ]
    cat_features = [
        "Gender", "Department", "Designation", "Education", "Work_Mode",
        "Promotion_Status", "Recruitment_Source", "Employee_Type"
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), num_features),
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), cat_features)
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Fit preprocessor
    X_train_proc = preprocessor.fit_transform(X_train)
    X_test_proc = preprocessor.transform(X_test)

    # Extract transformed feature names
    cat_encoder = preprocessor.named_transformers_['cat']
    encoded_cat_names = cat_encoder.get_feature_names_out(cat_features).tolist()
    all_feature_names = num_features + encoded_cat_names

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42, class_weight='balanced'),
        "Random Forest": RandomForestClassifier(n_estimators=150, max_depth=12, random_state=42, class_weight='balanced'),
        "XGBoost": XGBClassifier(n_estimators=150, learning_rate=0.05, max_depth=6, random_state=42, eval_metric='logloss')
    }

    results = {}
    best_model_name = None
    best_f1 = -1
    best_pipeline = None

    for name, model in models.items():
        model.fit(X_train_proc, y_train)
        y_pred = model.predict(X_test_proc)
        y_proba = model.predict_proba(X_test_proc)[:, 1] if hasattr(model, "predict_proba") else y_pred

        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        roc_auc = roc_auc_score(y_test, y_proba)
        fpr, tpr, _ = roc_curve(y_test, y_proba)

        results[name] = {
            "Accuracy": round(float(acc), 4),
            "Precision": round(float(prec), 4),
            "Recall": round(float(rec), 4),
            "F1_Score": round(float(f1), 4),
            "ROC_AUC": round(float(roc_auc), 4),
            "FPR": fpr.tolist(),
            "TPR": tpr.tolist()
        }

        if f1 > best_f1:
            best_f1 = f1
            best_model_name = name
            best_pipeline = (preprocessor, model)

    # Feature Importance for Best Model (if tree-based or linear weights)
    best_model = best_pipeline[1]
    if hasattr(best_model, "feature_importances_"):
        importances = best_model.feature_importances_
    elif hasattr(best_model, "coef_"):
        importances = np.abs(best_model.coef_[0])
    else:
        importances = np.zeros(len(all_feature_names))

    feature_imp_df = pd.DataFrame({
        "Feature": all_feature_names,
        "Importance": importances
    }).sort_values("Importance", ascending=False)

    # Save artifacts
    model_artifact = {
        "best_model_name": best_model_name,
        "preprocessor": preprocessor,
        "model": best_model,
        "feature_names": all_feature_names,
        "feature_cols": feature_cols,
        "num_features": num_features,
        "cat_features": cat_features
    }

    with open(os.path.join(output_dir, "attrition_model.pkl"), "wb") as f:
        pickle.dump(model_artifact, f)

    feature_imp_df.head(20).to_csv(os.path.join(output_dir, "feature_importance.csv"), index=False)
    
    with open(os.path.join(output_dir, "model_metrics.json"), "w") as f:
        json.dump(results, f, indent=4)

    print(f"Model Training Completed. Best Model: {best_model_name} (F1 Score: {best_f1:.4f})")
    return results, feature_imp_df

if __name__ == "__main__":
    train_attrition_models()
