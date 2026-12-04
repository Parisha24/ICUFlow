
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from config import engine


# 1. Load the baseline dataset from PostgreSQL
query = """
SELECT *
FROM baseline_readmission_features
"""

df = pd.read_sql(query, engine)

print("Dataset loaded successfully!")
print("Original shape:", df.shape)


# 2. Separate train, validation and test data
train_df = df[df["dataset_split"] == "train"].copy()
val_df = df[df["dataset_split"] == "validation"].copy()
test_df = df[df["dataset_split"] == "test"].copy()

target = "target_readmission_30d"

# Columns that must never be model predictors
drop_columns = [
    "encounter_id",
    "patient_nbr",
    "dataset_split",
    target
]

X_train = train_df.drop(columns=drop_columns)
X_val = val_df.drop(columns=drop_columns)
X_test = test_df.drop(columns=drop_columns)

y_train = train_df[target].astype(int)
y_val = val_df[target].astype(int)
y_test = test_df[target].astype(int)


# 3. Identify categorical and numerical columns
categorical_columns = X_train.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

numerical_columns = [
    col for col in X_train.columns
    if col not in categorical_columns
]

print("\nCategorical columns:", categorical_columns)
print("\nNumerical columns:", numerical_columns)


# 4. Build preprocessing pipelines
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


# 5. Fit ONLY on training data
X_train_processed = preprocessor.fit_transform(X_train)

# Validation and test use the same fitted preprocessing
X_val_processed = preprocessor.transform(X_val)
X_test_processed = preprocessor.transform(X_test)


# 6. Verify the result
print("\nPREPROCESSING COMPLETED")

print("X_train_processed:", X_train_processed.shape)
print("X_val_processed:", X_val_processed.shape)
print("X_test_processed:", X_test_processed.shape)

print("\nTarget shapes:")
print("y_train:", y_train.shape)
print("y_val:", y_val.shape)
print("y_test:", y_test.shape)

print("\nTarget values:", sorted(y_train.unique()))

print("\nMissing values after preprocessing:")
print("Train:", pd.isna(X_train_processed.data).sum()
      if hasattr(X_train_processed, "data")
      else pd.isna(X_train_processed).sum())

print("\nNo model has been trained yet.")
