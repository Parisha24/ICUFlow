import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from config import DB_SETTINGS


# --------------------------------------------------
# 1. Connect to PostgreSQL using config.py
# --------------------------------------------------

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_SETTINGS["user"],
    password=DB_SETTINGS["password"],
    host=DB_SETTINGS["host"],
    port=DB_SETTINGS["port"],
    database=DB_SETTINGS["dbname"]
)

engine = create_engine(connection_url)


# --------------------------------------------------
# 2. Load baseline feature table
# --------------------------------------------------

query = """
SELECT *
FROM baseline_readmission_features
"""

df = pd.read_sql(query, engine)

print("Dataset loaded successfully!")
print("Shape:", df.shape)


# --------------------------------------------------
# 3. Separate train / validation / test
# --------------------------------------------------

train_df = df[df["dataset_split"] == "train"].copy()
val_df = df[df["dataset_split"] == "validation"].copy()
test_df = df[df["dataset_split"] == "test"].copy()

print("\nSplit sizes:")
print("Train:", train_df.shape)
print("Validation:", val_df.shape)
print("Test:", test_df.shape)


# --------------------------------------------------
# 4. Define target
# --------------------------------------------------

target = "target_readmission_30d"

y_train = train_df[target]
y_val = val_df[target]
y_test = test_df[target]


# --------------------------------------------------
# 5. Remove IDs, split column and target
# --------------------------------------------------

drop_columns = [
    "encounter_id",
    "patient_nbr",
    "dataset_split",
    target
]

X_train = train_df.drop(columns=drop_columns)
X_val = val_df.drop(columns=drop_columns)
X_test = test_df.drop(columns=drop_columns)


# --------------------------------------------------
# 6. Display final ML dataset
# --------------------------------------------------

print("\nFinal ML dataset:")
print("X_train:", X_train.shape)
print("X_val:", X_val.shape)
print("X_test:", X_test.shape)


# --------------------------------------------------
# 7. Display target distribution
# --------------------------------------------------

print("\nTarget distribution:")

print("Train:")
print(y_train.value_counts())

print("\nValidation:")
print(y_val.value_counts())

print("\nTest:")
print(y_test.value_counts())


# --------------------------------------------------
# 8. Display feature columns
# --------------------------------------------------

print("\nFeature columns:")
print(X_train.columns.tolist())