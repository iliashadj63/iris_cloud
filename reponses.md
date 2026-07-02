# Réponses aux questions du livrable (Partie 8)

**1. [cite_start]Quelle différence faites-vous entre CI et CD ?** [cite: 231]
La CI (Continuous Integration) consiste à automatiser l'installation des dépendances, la vérification du code et l'entraînement du modèle à chaque modification (commit). Le CD (Continuous Deployment) automatise la livraison ou la mise en production de cet artefact une fois qu'il a passé la validation automatique avec succès.

**2. [cite_start]Quel est le rôle d'un trigger ?** [cite: 232]
Il s'agit du déclencheur (l'événement) qui démarre automatiquement la pipeline. Dans un environnement réel, cela peut être un `git push` sur une branche spécifique, la création d'une *Pull Request*, ou une exécution planifiée (par exemple, tous les dimanches à minuit).

**3. [cite_start]Pourquoi utiliser un fichier YAML pour décrire une pipeline ?** [cite: 233]
C'est un format de sérialisation de données léger, très lisible par l'humain et indépendant du langage de programmation. Il permet de faire de l'"Infrastructure as Code" et constitue le standard universel pour configurer les outils de CI/CD modernes comme GitHub Actions ou GitLab CI.

**4. [cite_start]Quels avantages apporte l'automatisation dans un projet ML ?** [cite: 234]
Elle garantit la reproductibilité absolue des entraînements, fait gagner un temps précieux en évitant les tâches manuelles répétitives, élimine le risque d'erreur humaine et permet de tracer rigoureusement les métriques d'un modèle avant d'autoriser son déploiement.

**5. [cite_start]Pourquoi est-il risqué de déployer un modèle sans étape de validation ?** [cite: 235]
Contrairement à un code logiciel classique qui "compile ou plante", un modèle de Machine Learning génère toujours des résultats de façon silencieuse, même s'ils sont faux. Sans validation automatique bloquante, on prend le risque d'écraser un modèle de production performant par un nouveau modèle ayant une mauvaise *accuracy* ou ayant subi du *Data Drift*.