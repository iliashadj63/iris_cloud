import yaml
import subprocess
import sys

def run_pipeline():
    # Lecture du fichier YAML
    with open('pipeline.yml', 'r') as f:
        pipeline = yaml.safe_load(f)

    for step in pipeline['steps']:
        name = step['name']
        command = step['run']

        # Exécuter la commande
        result = subprocess.run(command, shell=True, capture_output=True, text=True)

        if result.returncode == 0:
            if name == 'EVALUATE':
                # Lire et afficher le rapport d'accuracy
                with open('reports/report.txt', 'r') as r:
                    print(f"[{name}] {r.read().strip()}")
            else:
                print(f"[{name}] OK")
        else:
            print(f"[{name}] ERROR")
            print(result.stderr)
            print("[PIPELINE] FAILED")
            sys.exit(1)

    print("[PIPELINE] SUCCESS")

if __name__ == '__main__':
    run_pipeline()