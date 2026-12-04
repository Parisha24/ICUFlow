
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    roc_auc_score,
    average_precision_score
)

from config import engine


# 1. Load the dataset
query = """
SELECT *
FROM baseline_readmission_features
"""

df = pd.read_sql(query, engine)

train_df = df[df["dataset_split"] == "train"].copy()
val_df = df[df["dataset_split"] == "validation"].copy()

target = "target_readmission_30d"

drop_columns = [
    "encounter_id",
    "patient_nbr",
    "dataset_split",
    target,
    "admission_type_code",
    "emergency_admission"
]

X_train = train_df.drop(columns=drop_columns, errors="ignore")
X_val = val_df.drop(columns=drop_columns, errors="ignore")

y_train = train_df[target].astype(int)
y_val = val_df[target].astype(int)


# 2. Identify categorical and numerical features
categorical_columns = X_train.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

categorical_id_columns = [
    "admission_type_id",
    "discharge_disposition_id",
    "admission_source_id"
]

for column in categorical_id_columns:
    if column in X_train.columns and column not in categorical_columns:
        categorical_columns.append(column)

numerical_columns = [
    col for col in X_train.columns
    if col not in categorical_columns
]


# 3. Create preprocessing pipelines
numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_pipeline, numerical_columns),
        ("cat", categorical_pipeline, categorical_columns)
    ],
    remainder="drop"
)


# 4. Create and train the model
model = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

print("Training Logistic Regression...")
model.fit(X_train, y_train)

print("Training completed.")


# 5. Get probabilities on validation data
y_val_prob = model.predict_proba(X_val)[:, 1]

print("\nValidation readmission rate:",
      round(y_val.mean(), 4))

print("ROC-AUC:",
      round(roc_auc_score(y_val, y_val_prob), 4))

print("Average Precision:",
      round(average_precision_score(y_val, y_val_prob), 4))


# 6. Compare different thresholds
thresholds = [0.20, 0.30, 0.40, 0.50, 0.60]

results = []

for threshold in thresholds:

    y_pred = (y_val_prob >= threshold).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_val,
        y_pred,
        labels=[0, 1]
    ).ravel()

    precision = precision_score(
        y_val, y_pred, zero_division=0
    )

    recall = recall_score(
        y_val, y_pred, zero_division=0
    )

    f1 = f1_score(
        y_val, y_pred, zero_division=0
    )

    specificity = tn / (tn + fp) if (tn + fp) else 0

    results.append({
        "threshold": threshold,
        "predicted_readmissions": int(y_pred.sum()),
        "true_positives": int(tp),
        "false_positives": int(fp),
        "false_negatives": int(fn),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "specificity": round(specificity, 4)
    })


# 7. Display the comparison
results_df = pd.DataFrame(results)

print("\n========== THRESHOLD COMPARISON ==========")
print(results_df.to_string(index=False))

print("\nTest data has not been used.")
