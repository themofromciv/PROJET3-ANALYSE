# Optimisation d'Investissement Boursier

Ce projet implémente et compare deux algorithmes pour résoudre le problème de sélection d'actions avec contrainte budgétaire, également connu sous le nom de problème du sac à dos (knapsack problem).

## Problème

Un investisseur dispose d'un budget limité (par défaut 500 000 F CFA) pour investir dans des actions. Chaque action a un coût d'achat et un pourcentage de profit attendu après 2 ans. L'objectif est de sélectionner les actions à acheter pour **maximiser le profit total**, en respectant les contraintes suivantes :

- Budget total dépensé ≤ Budget maximum
- Chaque action peut être achetée **au plus une fois**
- Pas d'achat fractionné (quantités entières : 0 ou 1)

## Structure du Projet

```
app/
├── data/                           # Jeux de données CSV
│   ├── data_test.csv               # Petit jeu de test (5 actions)
│   ├── dataset1_Python_P3.csv     # Dataset principal (19 actions)
│   └── dataset2_Python_P3.csv     # Dataset secondaire (19 actions)
├── src/                            # Code source
│   ├── __init__.py                 # Package Python
│   ├── bruteforce.py              # Algorithme force brute
│   ├── optimized.py               # Algorithme optimisé (DP)
│   ├── utils.py                   # Fonctions utilitaires
│   └── analyzer.py                # Comparaison des algorithmes
├── results/                        # Résultats des analyses (généré)
│   ├── comparison_results.txt      # Tableau comparatif
│   └── summary_report.txt          # Rapport détaillé
├── main.py                         # Script principal
├── requirements.txt                # Dépendances Python
└── README.md                       # Cette documentation
```

## Algorithmes Implémentés

### 1. Force Brute (`bruteforce.py`)
- **Principe** : Explore toutes les combinaisons possibles d'actions
- **Complexité** : O(2^n) où n est le nombre d'actions
- **Avantages** : Garantit la solution optimale
- **Inconvénients** : Très lent pour un grand nombre d'actions (>20)
- **Usage** : Limité aux petits datasets pour validation

### 2. Programmation Dynamique (`optimized.py`)
- **Principe** : Résout le problème du sac à dos de manière optimale
- **Complexité** : O(n × W) où n = nombre d'actions, W = budget maximum
- **Avantages** : Efficace même pour de gros datasets, garantit l'optimalité
- **Inconvénients** : Utilise plus de mémoire
- **Usage** : Solution recommandée pour tous les datasets

## Installation et Utilisation

### Prérequis
- Python 3.6 ou supérieur
- Aucune dépendance externe (utilise uniquement les bibliothèques standards)

### Installation
```bash
# Cloner ou télécharger le projet
cd app/

# Aucune installation requise (pas de dépendances externes)
```

### Utilisation

#### 1. Analyse avec les datasets par défaut
```bash
python main.py
```

#### 2. Analyse d'un dataset spécifique
```bash
python main.py --dataset data/data_test.csv
```

#### 3. Analyse de tous les datasets disponibles
```bash
python main.py --all
```

#### 4. Personnaliser le budget
```bash
python main.py --budget 1000000
```

#### 5. Spécifier le dossier de sortie
```bash
python main.py --output mes_resultats
```

#### 6. Affichage détaillé
```bash
python main.py --verbose
```

### Exemples d'utilisation complète
```bash
# Analyse complète avec budget personnalisé
python main.py --all --budget 750000 --output resultats_750k

# Test rapide sur un petit dataset
python main.py --dataset data/data_test.csv --verbose
```

## Format des Données d'Entrée

Les fichiers CSV doivent contenir les colonnes suivantes :

| Colonne     | Type    | Description                                    |
|-------------|---------|------------------------------------------------|
| `id`        | string  | Identifiant unique de l'action (ex: "Share-ABCD") |
| `cost`      | number  | Coût de l'action en F CFA (entier)            |
| `profit_pct`| number  | Pourcentage de profit attendu (décimal 0-1)   |

### Exemple de fichier CSV :
```csv
id,cost,profit_pct
Share-ABCD,1000,0.15
Share-EFGH,2000,0.10
Share-IJKL,1500,0.20
```

## Résultats et Sorties

### Fichiers générés dans le dossier `results/` :

1. **`comparison_results.txt`** : Tableau comparatif des performances
   - Temps d'exécution de chaque algorithme
   - Profits et coûts obtenus
   - Nombre d'actions sélectionnées

2. **`summary_report.txt`** : Rapport détaillé par dataset
   - Analyse complète de chaque jeu de données
   - Comparaison détaillée des résultats

### Affichage console :
- Progression en temps réel
- Actions sélectionnées pour chaque algorithme
- Temps d'exécution et métriques de performance

## Analyse de Complexité

| Algorithme           | Temps          | Espace    | Cas d'usage                    |
|---------------------|----------------|-----------|--------------------------------|
| Force brute         | O(2^n)         | O(n)      | Validation (n ≤ 20)           |
| Programmation dynamique | O(n × W)   | O(n × W)  | Production (tous datasets)     |

Où :
- `n` = nombre d'actions
- `W` = budget maximum

## Validation et Tests

Le projet inclut plusieurs jeux de données pour valider les algorithmes :

- **`data_test.csv`** : 5 actions (test rapide)
- **`dataset1_Python_P3.csv`** : 19 actions (dataset principal)
- **`dataset2_Python_P3.csv`** : 19 actions (dataset alternatif)

Pour les petits datasets (≤20 actions), les deux algorithmes sont exécutés et leurs résultats comparés pour garantir la cohérence.

## Résultats Attendus avec Sienna

Le projet permet de comparer les résultats obtenus avec ceux de "Sienna" mentionnés dans le cahier des charges :

- **Dataset 1** : Profit attendu ≈ 196 610 F CFA
- **Dataset 2** : Profit attendu ≈ 193 780 F CFA

## Contribution et Développement

### Structure du code :
- **Modularité** : Chaque algorithme dans son propre module
- **Réutilisabilité** : Fonctions utilitaires partagées
- **Extensibilité** : Facile d'ajouter de nouveaux algorithmes
- **Documentation** : Code commenté et documenté

### Ajout d'un nouvel algorithme :
1. Créer un nouveau fichier dans `src/`
2. Implémenter une fonction `run_algorithm(file_path, max_budget)`
3. Ajouter l'appel dans `analyzer.py`

## Licence

Ce projet est développé dans un cadre éducatif.

## Auteur

[Votre Nom] - Projet d'analyse décisionnelle
