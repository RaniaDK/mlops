# ===== 1. Importer les bibliothèques =====
import shutil
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# ===== 2. Lire et préparer les données =====
df = pd.read_csv("churn_data.csv")

# Séparer les variables explicatives et la variable cible
X = pd.get_dummies(
    df.drop(columns=["churn"]),
    columns=["abonnement"]
)

y = df["churn"]

# ===== 3. Entraîner le modèle =====
modele = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

modele.fit(X, y)

# ===== 4. Sauvegarder le modèle =====
# Supprimer l'ancien dossier model s'il existe
shutil.rmtree("model", ignore_errors=True)

# Enregistrer le modèle avec MLflow
mlflow.sklearn.save_model(
    modele,
    "model",
    serialization_format="cloudpickle"
)

# ===== 5. Afficher un message de confirmation =====
print("Modèle entraîné et écrit dans le dossier model/")