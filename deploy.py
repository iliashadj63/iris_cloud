import shutil

# Copier le modèle validé dans le dossier de production
shutil.copy('model.joblib', 'production/model.joblib')