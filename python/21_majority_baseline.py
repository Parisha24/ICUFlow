
import pandas as pd

from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

from config import engine


# 1. Load the baseline dataset
query = """
SELECT *
FROM baseline_readmission_features
"""

df = pd.read_sql(query, engine)

# Use the same training and validation splits
train_df = df[df["dataset_split"] == "train"].copy()
val_df = df[df["dataset_split"] == "validation"].copy()

target = "target_readmission_30d"

y_train = train_df[target].astype(int)
y_val = val_df[target].astype(int)

print("Training encounters:", len(y_train))
print("Validation encounters:", len(y_val))

print("\nTraining target distribution:")
print(y_train.value_counts())

# 2. Create a simple model that always predicts
# the most common class in the training data
model = DummyClassifier(strategy="most_frequent")

# 3. Fit the baseline
model.fit(
    train_df[[target]],
    y_train
)

# 4. Predict on validation data
y_pred = model.predict(val_df[[target]])

# 5. Evaluate its predictions
tn, fp, fn, tp = confusion_matrix(
    y_val,
    y_pred,
    labels=[0, 1]
).ravel()

print("\n========== MAJORITY-CLASS BASELINE ==========")

print("Accuracy:",
      round(accuracy_score(y_val, y_pred), 4))

print("Precision:",
      round(precision_score(y_val, y_pred, zero_division=0), 4))

print("Recall:",
      round(recall_score(y_val, y_pred, zero_division=0), 4))

print("F1-score:",
      round(f1_score(y_val, y_pred, zero_division=0), 4))

specificity = tn / (tn + fp) if (tn + fp) else 0
print("Specificity:", round(specificity, 4))

print("\nConfusion Matrix:")
print(confusion_matrix(y_val, y_pred))

print("\nClassification Report:")
print(classification_report(
    y_val,
    y_pred,
    labels=[0, 1],
    target_names=["No 30-day readmission", "30-day readmission"],
    zero_division=0
))

print("\nThis baseline does not learn clinical patterns.")
print("Test data has not been used.")
