import joblib
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# 1. Charger et préparer le dataset Iris
data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.2, random_state=42)

# 2. Entraîner le modèle
clf = RandomForestClassifier(random_state=42)
clf.fit(X_train, y_train)

# 3. Sauvegarder le modèle et les données de test pour l'évaluation
joblib.dump(clf, 'model.joblib')
joblib.dump((X_test, y_test), 'test_data.joblib')