
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    ConfusionMatrixDisplay,
    classification_report
)
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

df = pd.read_csv("data/processed/spacex_cleaned.csv")

# Keep records with known landing outcomes
df = df.dropna(subset=["landing_success"]).copy()

df["landing_success"] = df["landing_success"].astype(int)

# Select features that are available in the collected data
features = ["flight_number", "year", "rocket_id", "launchpad_id"]
X = df[features]
y = df["landing_success"]

if y.nunique() < 2:
    raise ValueError("The dataset needs both landing outcome classes.")

if y.value_counts().min() < 2:
    raise ValueError("Not enough examples in each class for a stratified split.")

numeric_features = ["flight_number", "year"]
categorical_features = ["rocket_id", "launchpad_id"]

preprocessor = ColumnTransformer([
    ("numeric", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]), numeric_features),

    ("categorical", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical_features)
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(max_depth=5, random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=200, random_state=42, class_weight="balanced"
    ),
    "SVM": SVC(class_weight="balanced")
}

results = []
best_model = None
best_name = None
best_f1 = -1

for name, model in models.items():
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    })

    print(f"\n{name}")
    print(classification_report(y_test, predictions, zero_division=0))

    if f1 > best_f1:
        best_f1 = f1
        best_model = pipeline
        best_name = name
        best_predictions = predictions

results_df = pd.DataFrame(results)
print("\nModel comparison:")
print(results_df.to_string(index=False))

results_df.to_csv(
    "data/processed/model_comparison.csv",
    index=False
)

print("\nBest model based on F1 score:", best_name)

ConfusionMatrixDisplay.from_predictions(
    y_test,
    best_predictions,
    display_labels=["Unsuccessful", "Successful"],
    cmap="Blues"
)

plt.title(f"Confusion Matrix - {best_name}")
plt.tight_layout()
plt.savefig("data/processed/confusion_matrix.png")
plt.show()
