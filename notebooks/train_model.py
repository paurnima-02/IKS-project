import sys
from pathlib import Path
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))

from recommendation_engine import recommend

DATA = ROOT / "data" / "IKS_Water_Conservation_Dataset.xlsx"
MODEL_PATH = ROOT / "models" / "iks_recommendation_model.pkl"
LABEL_PATH = ROOT / "data" / "iks_domain_labels.csv"

df = pd.read_excel(DATA)

# IMPORTANT:
# The supplied Recommended_System column is not used as ML ground truth because
# exploratory checks show it is weakly related to the environmental features.
# Instead, we create transparent domain-informed labels with the IKS rule engine.
df["Domain_Recommended_System"] = df.apply(
    lambda r: recommend(r.to_dict())[0], axis=1
)

features = [
    "State", "Annual_Rainfall_mm", "Soil_Type", "Terrain",
    "Water_Table_Depth_m", "Population_Density",
    "Agricultural_Land_Percent", "Ancient_Water_System",
    "Storage_Capacity_ML", "Maintenance_Score",
    "Annual_Water_Saved_ML", "Water_Scarcity_Level"
]
target = "Domain_Recommended_System"

X = df[features]
y = df[target]

categorical = X.select_dtypes(include=["object"]).columns.tolist()
numeric = [c for c in features if c not in categorical]

preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical)
], remainder="passthrough")

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=300,
        random_state=42,
        class_weight="balanced"
    ))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

model.fit(X_train, y_train)
pred = model.predict(X_test)

print("=" * 60)
print("IKS ML MODEL TRAINING")
print("=" * 60)
print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))
print("Accuracy:", round(accuracy_score(y_test, pred), 4))
print("\nClassification report:\n")
print(classification_report(y_test, pred, zero_division=0))
print("\nConfusion matrix:\n")
print(confusion_matrix(y_test, pred))

joblib.dump(model, MODEL_PATH)
df.to_csv(LABEL_PATH, index=False)

print("\nSaved model:", MODEL_PATH)
print("Saved labelled dataset:", LABEL_PATH)
