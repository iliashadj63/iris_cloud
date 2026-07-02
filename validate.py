import sys

# 1. Lire l'accuracy depuis le rapport
with open('reports/report.txt', 'r') as f:
    acc = float(f.read().split('=')[1].strip())

# 2. Valider la condition
if acc >= 0.90:
    sys.exit(0) # Succès, la pipeline continue
else:
    sys.exit(1) # Échec : interrompt la pipeline