
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    brier_score_loss
)

from config import engine


# --------------------------------------------------
# 1. Load the baseline dataset
# --------------------------------------------------

query = """
SELECT *
FROM baseline_readmission_features
"""

df = pd.read_sql(query, engine)

print("Dataset loaded:", df.shape)


# --------------------------------------------------
# 2. Separate training and validation data
# --------------------------------------------------

train_df = df[df["dataset_split"] == "train"].copy()
val_df = df[df["dataset_split"] == "validation"].copy()

target = "target_readmission_30d"

drop_columns = [
    "encounter_id",
    "patient_nbr",
    "dataset_split",
    target
]

# Remove redundant predictors identified during review
redundant_columns = [
    "admission_type_code",
    "emergency_admission"
]

X_train = train_df.drop(
    columns=drop_columns + redundant_columns,
    errors="ignore"
)

X_val = val_df.drop(
    columns=drop_columns + redundant_columns,
    errors="ignore"
)

y_train = train_df[target].astype(int)
y_val = val_df[target].astype(int)


# --------------------------------------------------
# 3. Identify categorical and numerical features
# --------------------------------------------------

categorical_columns = X_train.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# These numeric IDs represent categories, not quantities
categorical_id_columns = [
    "admission_type_id",
    "discharge_disposition_id",
    "admission_source_id"
]

for column in categorical_id_columns:
    if column in X_train.columns and column not in categorical_columns:
        categorical_columns.append(column)

numerical_columns = [
    column for column in X_train.columns
    if column not in categorical_columns
]

print("Categorical features:", len(categorical_columns))
print("Numerical features:", len(numerical_columns))


# --------------------------------------------------
# 4. Build the preprocessing pipeline
# --------------------------------------------------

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


# --------------------------------------------------
# 5. Build the complete model pipeline
# --------------------------------------------------

model = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])


# --------------------------------------------------
# 6. Train using training data only
# --------------------------------------------------

print("\nTraining Logistic Regression...")

model.fit(X_train, y_train)

print("Training completed!")


# --------------------------------------------------
# 7. Predict on validation data
# --------------------------------------------------

y_val_pred = model.predict(X_val)
y_val_prob = model.predict_proba(X_val)[:, 1]


# --------------------------------------------------
# 8. Evaluate validation predictions
# --------------------------------------------------

print("\n========== VALIDATION RESULTS ==========")

print("Accuracy:",
      round(accuracy_score(y_val, y_val_pred), 4))

print("Precision:",
      round(precision_score(y_val, y_val_pred, zero_division=0), 4))

print("Recall:",
      round(recall_score(y_val, y_val_pred, zero_division=0), 4))

print("F1-score:",
      round(f1_score(y_val, y_val_pred, zero_division=0), 4))

print("ROC-AUC:",
      round(roc_auc_score(y_val, y_val_prob), 4))

print("Average Precision (PR-AUC summary):",
      round(average_precision_score(y_val, y_val_prob), 4))

print("Brier Score:",
      round(brier_score_loss(y_val, y_val_prob), 4))

print("\nConfusion Matrix:")
print(confusion_matrix(y_val, y_val_pred))

print("\nClassification Report:")
print(classification_report(
    y_val,
    y_val_pred,
    target_names=["No 30-day readmission", "30-day readmission"],
    zero_division=0
))

print("\nTest data has not been used.")
