
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import average_precision_score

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
# 2. IDENTIFY CATEGORICAL AND NUMERICAL FEATURES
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


# --------------------------------------------------
# 3. PREPROCESS THE FEATURES
# --------------------------------------------------

numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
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
# 4. CREATE AND TRAIN RANDOM FOREST
# --------------------------------------------------

model = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=150,
        max_depth=16,
        min_samples_leaf=5,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ))
])

print("Training Random Forest...")
model.fit(X_train, y_train)
print("Training completed!")


# --------------------------------------------------
# 5. CHECK VALIDATION PERFORMANCE
# --------------------------------------------------

y_val_prob = model.predict_proba(X_val)[:, 1]

baseline_ap = average_precision_score(y_val, y_val_prob)

print("\nValidation Average Precision:", round(baseline_ap, 4))


# --------------------------------------------------
# 6. CALCULATE PERMUTATION IMPORTANCE
# --------------------------------------------------

print("\nCalculating feature importance...")
print("This may take a few minutes.")

importance = permutation_importance(
    model,
    X_val,
    y_val,
    scoring="average_precision",
    n_repeats=3,
    random_state=42,
    n_jobs=1
)


# --------------------------------------------------
# 7. ORGANIZE AND DISPLAY THE RESULTS
# --------------------------------------------------

importance_df = pd.DataFrame({
    "Feature": X_val.columns,
    "Importance_Mean": importance.importances_mean,
    "Importance_Std": importance.importances_std
})

importance_df = importance_df.sort_values(
    by="Importance_Mean",
    ascending=False
).reset_index(drop=True)

print("\n" + "=" * 65)
print("TOP 20 FEATURES BY PERMUTATION IMPORTANCE")
print("=" * 65)

print(
    importance_df.head(20).to_string(
        index=False,
        float_format=lambda value: f"{value:.5f}"
    )
)


# --------------------------------------------------
# 8. SAVE THE RESULTS
# --------------------------------------------------

output_path = "feature_importance_results.csv"

importance_df.to_csv(output_path, index=False)

print("\nResults saved to:", output_path)
print("Test data has not been used.")
