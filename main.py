#!/usr/bin/env python3
"""
Script principal pour l'analyse d'optimisation d'investissement boursier

Ce script compare deux algorithmes :
1. Force brute : Exploration exhaustive (pour petits datasets)
2. Programmation dynamique : Solution optimisée

Usage:
    python main.py                          # Utilise les datasets par défaut
    python main.py --dataset data/test.csv  # Utilise un dataset spécifique
    python main.py --all                    # Analyse tous les datasets disponibles
"""

import argparse
import sys
from pathlib import Path
from src.analyzer import compare_algorithms, generate_summary_report

def get_available_datasets(data_dir):
    """
    Récupère la liste des datasets disponibles
    
    Args:
        data_dir: Répertoire des données
        
    Returns:
        dict: Dictionnaire {nom: chemin} des datasets
    """
    datasets = {}
    data_path = Path(data_dir)
    
    if data_path.exists():
        for csv_file in data_path.glob('*.csv'):
            name = csv_file.stem
            datasets[name] = str(csv_file)
    
    return datasets

def main():
    """Fonction principale"""
    parser = argparse.ArgumentParser(
        description='Analyse des algorithmes d\'optimisation d\'investissement',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples d'utilisation:
  python main.py                           # Datasets par défaut
  python main.py --dataset data/test.csv   # Dataset spécifique
  python main.py --all                     # Tous les datasets
  python main.py --budget 1000000          # Budget personnalisé
        """
    )
    
    parser.add_argument(
        '--dataset', 
        help='Chemin vers un fichier de données CSV spécifique'
    )
    parser.add_argument(
        '--all', 
        action='store_true',
        help='Analyser tous les datasets disponibles dans le dossier data/'
    )
    parser.add_argument(
        '--budget', 
        type=int, 
        default=500000,
        help='Budget maximum en FCFA (défaut: 500000)'
    )
    parser.add_argument(
        '--output', 
        default='results',
        help='Dossier de sortie pour les résultats (défaut: results)'
    )
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Affichage détaillé'
    )
    
    args = parser.parse_args()
    
    # Déterminer le répertoire de base
    base_dir = Path(__file__).parent
    data_dir = base_dir / 'data'
    
    # Vérifier que le dossier data existe
    if not data_dir.exists():
        print(f"Erreur: Le dossier de données '{data_dir}' n'existe pas.")
        return 1
    
    # Déterminer les datasets à analyser
    datasets = {}
    
    if args.dataset:
        # Dataset spécifique
        dataset_path = Path(args.dataset)
        if not dataset_path.exists():
            print(f"Erreur: Le fichier '{args.dataset}' n'existe pas.")
            return 1
        datasets[dataset_path.stem] = str(dataset_path)
        
    elif args.all:
        # Tous les datasets disponibles
        datasets = get_available_datasets(data_dir)
        if not datasets:
            print(f"Aucun fichier CSV trouvé dans '{data_dir}'.")
            return 1
            
    else:
        # Datasets par défaut
        default_datasets = ['data_test', 'dataset1_Python_P3', 'dataset2_Python_P3']
        for name in default_datasets:
            file_path = data_dir / f'{name}.csv'
            if file_path.exists():
                datasets[name] = str(file_path)
        
        if not datasets:
            print("Aucun dataset par défaut trouvé. Utilisez --all ou --dataset.")
            return 1
    
    # Afficher les informations de démarrage
    print("="*80)
    print("ANALYSE D'OPTIMISATION D'INVESTISSEMENT BOURSIER")
    print("="*80)
    print(f"Budget maximum: {args.budget:,} FCFA")
    print(f"Datasets à analyser: {len(datasets)}")
    for name, path in datasets.items():
        print(f"  - {name}: {path}")
    print(f"Dossier de sortie: {args.output}")
    print("="*80)
    
    try:
        # Exécuter la comparaison
        results = compare_algorithms(datasets, args.output, args.budget)
        
        # Générer le rapport de synthèse
        generate_summary_report(results, args.output)
        
        # Afficher un résumé final
        print("\n" + "="*80)
        print("ANALYSE TERMINÉE AVEC SUCCÈS")
        print("="*80)
        print(f"Résultats sauvegardés dans le dossier: {args.output}")
        print("Fichiers générés:")
        print(f"  - comparison_results.txt  : Tableau comparatif")
        print(f"  - summary_report.txt      : Rapport détaillé")
        
        return 0
        
    except Exception as e:
        print(f"\nErreur lors de l'analyse: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
