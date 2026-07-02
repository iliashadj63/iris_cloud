import joblib
from sklearn.metrics import accuracy_score

# 1. Charger le modèle et les données
clf = joblib.load('model.joblib')
X_test, y_test = joblib.load('test_data.joblib')

# 2. Évaluer
preds = clf.predict(X_test)
acc = accuracy_score(y_test, preds)

# 3. Générer le rapport dans le dossier reports
with open('reports/report.txt', 'w') as f:
    f.write(f"Accuracy = {acc:.2f}\n")