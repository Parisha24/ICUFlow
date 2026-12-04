
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    brier_score_loss,
    confusion_matrix
)

from config import engine


# --------------------------------------------------
# 1. LOAD THE DATA
# --------------------------------------------------

query = "SELECT * FROM baseline_readmission_features"
df = pd.read_sql(query, engine)

target = "target_readmission_30d"

train_df = df[df["dataset_split"] == "train"].copy()
val_df = df[df["dataset_split"] == "validation"].copy()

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


# --------------------------------------------------
# 2. IDENTIFY FEATURE TYPES
# --------------------------------------------------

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
    column for column in X_train.columns
    if column not in categorical_columns
]

print("Dataset loaded:", df.shape)
print("Training encounters:", len(X_train))
print("Validation encounters:", len(X_val))
print("Categorical features:", len(categorical_columns))
print("Numerical features:", len(numerical_columns))


# --------------------------------------------------
# 3. CREATE PREPROCESSING PIPELINES
# --------------------------------------------------

# Logistic Regression benefits from numerical scaling.
lr_numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Random Forest does not require numerical scaling.
rf_numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


def create_preprocessor(numeric_pipeline):
    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numerical_columns),
            ("cat", categorical_pipeline, categorical_columns)
        ],
        remainder="drop"
    )


# --------------------------------------------------
# 4. DEFINE BOTH MODELS
# --------------------------------------------------

models = {
    "Logistic Regression": Pipeline(steps=[
        ("preprocessing", create_preprocessor(lr_numeric_pipeline)),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        ))
    ]),

    "Random Forest": Pipeline(steps=[
        ("preprocessing", create_preprocessor(rf_numeric_pipeline)),
        ("classifier", RandomForestClassifier(
            n_estimators=150,
            max_depth=16,
            min_samples_leaf=5,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ))
    ])
}


# --------------------------------------------------
# 5. TRAIN AND EVALUATE BOTH MODELS
# --------------------------------------------------

results = []
threshold_results = []

for model_name, model in models.items():

    print(f"\nTraining {model_name}...")

    # Fit preprocessing and model using training data only.
    model.fit(X_train, y_train)

    # Generate predictions on validation data.
    y_prob = model.predict_proba(X_val)[:, 1]
    y_pred = (y_prob >= 0.50).astype(int)

    # Calculate evaluation metrics.
    metrics = {
        "Model": model_name,
        "Accuracy": accuracy_score(y_val, y_pred),
        "Precision": precision_score(
            y_val, y_pred, zero_division=0
        ),
        "Recall": recall_score(
            y_val, y_pred, zero_division=0
        ),
        "F1-score": f1_score(
            y_val, y_pred, zero_division=0
        ),
        "ROC-AUC": roc_auc_score(y_val, y_prob),
        "Average Precision": average_precision_score(
            y_val, y_prob
        ),
        "Brier Score": brier_score_loss(y_val, y_prob)
    }

    results.append(metrics)

    print(f"\n{model_name} confusion matrix:")
    print(confusion_matrix(y_val, y_pred))

    print(f"{model_name} evaluation completed.")

    # Compare decision thresholds without retraining.
    for threshold in [0.30, 0.40, 0.50, 0.60]:

        threshold_pred = (y_prob >= threshold).astype(int)

        threshold_results.append({
            "Model": model_name,
            "Threshold": threshold,
            "Precision": precision_score(
                y_val, threshold_pred, zero_division=0
            ),
            "Recall": recall_score(
                y_val, threshold_pred, zero_division=0
            ),
            "F1-score": f1_score(
                y_val, threshold_pred, zero_division=0
            ),
            "Predicted Readmissions": int(threshold_pred.sum())
        })


# --------------------------------------------------
# 6. DISPLAY MODEL COMPARISON
# --------------------------------------------------

comparison_df = pd.DataFrame(results)

print("\n" + "=" * 75)
print("BASELINE MODEL COMPARISON")
print("=" * 75)

print(
    comparison_df.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}"
    )
)


# --------------------------------------------------
# 7. DISPLAY THRESHOLD COMPARISON
# --------------------------------------------------

threshold_df = pd.DataFrame(threshold_results)

print("\n" + "=" * 75)
print("THRESHOLD COMPARISON")
print("=" * 75)

print(
    threshold_df.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}"
    )
)


# --------------------------------------------------
# 8. SAVE THE COMPARISON RESULTS
# --------------------------------------------------

comparison_path = "model_comparison_results.csv"
threshold_path = "model_threshold_comparison.csv"

comparison_df.to_csv(comparison_path, index=False)
threshold_df.to_csv(threshold_path, index=False)

print("\nResults saved:")
print(comparison_path)
print(threshold_path)

print("\nTest data has not been used.")
