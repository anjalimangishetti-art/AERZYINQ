
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# 1. Load dataset
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "data" / "flight_delays.csv")

print("Original dataset:", df.shape)

# 2. Clean dataset
df = df[df["cancelled"] == False].copy()
df = df.dropna(subset=["arr_delay_min"])

# 3. Create target
df["delayed"] = (df["arr_delay_min"] >= 15).astype(int)

# 4. Extract date features
df["flight_date"] = pd.to_datetime(df["flight_date"])
df["month"] = df["flight_date"].dt.month
df["day_of_week"] = df["flight_date"].dt.day_of_week

# 5. Select features
features = [
    "carrier",
    "origin",
    "dest",
    "sched_dep_hour",
    "distance_mi",
    "month",
    "day_of_week"
]

X = df[features]
y = df["delayed"]

print("Training records:", len(df))
print("Delayed flights:", int(y.sum()))
print("Not delayed:", int((y == 0).sum()))

# 6. Separate feature types
categorical_features = ["carrier", "origin", "dest"]

numeric_features = [
    "sched_dep_hour",
    "distance_mi",
    "month",
    "day_of_week"
]

# 7. Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore"))
            ]),
            categorical_features
        ),
        (
            "numeric",
            SimpleImputer(strategy="median"),
            numeric_features
        )
    ]
)

# 8. Improved Random Forest
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=300,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        class_weight="balanced_subsample",
        random_state=42,
        n_jobs=-1
    ))
])

# 9. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 10. Train model
print("\nTraining improved AERZYNQ AI model...")

model.fit(X_train, y_train)

# 11. Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, zero_division=0)
recall = recall_score(y_test, predictions, zero_division=0)
f1 = f1_score(y_test, predictions, zero_division=0)

print("\nImproved Model Results")
print("----------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Precision:", round(precision * 100, 2), "%")
print("Recall:", round(recall * 100, 2), "%")
print("F1 Score:", round(f1 * 100, 2), "%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Not Delayed", "Delayed"],
    zero_division=0
))

# 12. Save improved model
joblib.dump(model, BASE_DIR / "delay_model.pkl")

print("\nImproved model saved successfully!")
