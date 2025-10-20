import time
import os
from pathlib import Path
from .bruteforce import run_bruteforce
from .optimized import run_optimized
from .utils import save_results

def compare_algorithms(datasets, output_dir='results', max_budget=500000):
    """
    Compare les performances des algorithmes sur différents jeux de données
    
    Args:
        datasets: Dictionnaire {nom: chemin_fichier} des jeux de données
        output_dir: Dossier de sortie pour les résultats
        max_budget: Budget maximum
        
    Returns:
        dict: Résultats de la comparaison
    """
    results = {}
    comparison_data = []
    
    # Créer le dossier de sortie s'il n'existe pas
    Path(output_dir).mkdir(exist_ok=True)
    
    for name, path in datasets.items():
        print(f"\n{'='*80}")
        print(f"TRAITEMENT DU JEU DE DONNÉES: {name.upper()}")
        print(f"{'='*80}")
        
        dataset_results = {'dataset': name, 'file_path': path}
        
        # Compter le nombre d'actions dans le dataset
        with open(path, 'r') as f:
            num_actions = len(f.readlines()) - 1  # -1 pour l'en-tête
        
        dataset_results['num_actions'] = num_actions
        
        # Exécuter la force brute uniquement pour les petits jeux de données
        if num_actions <= 20:  # Limite pour la force brute
            print(f"\n--- FORCE BRUTE ---")
            try:
                result_bf = run_bruteforce(path, max_budget)
                dataset_results['bruteforce'] = result_bf
                comparison_data.append({
                    'dataset': name,
                    'algorithm': 'Force brute',
                    'time': result_bf['time'],
                    'profit': result_bf['profit'],
                    'cost': result_bf['cost'],
                    'num_shares_selected': result_bf['num_shares']
                })
            except Exception as e:
                print(f"Erreur avec la force brute: {e}")
                dataset_results['bruteforce'] = {'error': str(e)}
        else:
            print(f"\n--- FORCE BRUTE IGNORÉE (trop d'actions: {num_actions}) ---")
            dataset_results['bruteforce'] = {'skipped': f'Trop d\'actions ({num_actions})'}
        
        # Toujours exécuter l'algorithme optimisé
        print(f"\n--- ALGORITHME OPTIMISÉ ---")
        try:
            result_opt = run_optimized(path, max_budget)
            dataset_results['optimized'] = result_opt
            comparison_data.append({
                'dataset': name,
                'algorithm': 'Optimisé (DP)',
                'time': result_opt['time'],
                'profit': result_opt['profit'],
                'cost': result_opt['cost'],
                'num_shares_selected': result_opt['num_shares']
            })
        except Exception as e:
            print(f"Erreur avec l'algorithme optimisé: {e}")
            dataset_results['optimized'] = {'error': str(e)}
        
        results[name] = dataset_results
    
    # Sauvegarder les résultats de comparaison
    save_comparison_results(comparison_data, output_dir)
    
    return results

def save_comparison_results(comparison_data, output_dir):
    """
    Sauvegarde les résultats de comparaison dans un fichier texte
    
    Args:
        comparison_data: Liste des résultats de comparaison
        output_dir: Dossier de sortie
    """
    output_file = Path(output_dir) / 'comparison_results.txt'
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("COMPARAISON DES ALGORITHMES D'OPTIMISATION D'INVESTISSEMENT\n")
        f.write("="*70 + "\n\n")
        
        f.write(f"{'Dataset':<15} | {'Algorithme':<15} | {'Temps (s)':<10} | {'Profit (€)':<15} | {'Coût (€)':<15} | {'Actions':<8}\n")
        f.write("-" * 90 + "\n")
        
        for data in comparison_data:
            f.write(f"{data['dataset']:<15} | {data['algorithm']:<15} | {data['time']:<10.4f} | "
                   f"{data['profit']:<15,.0f} | {data['cost']:<15,.0f} | {data['num_shares_selected']:<8}\n")
        
        f.write("\n" + "="*70 + "\n")
        f.write("ANALYSE:\n")
        f.write("- Force brute: Garantit la solution optimale mais limitée aux petits datasets\n")
        f.write("- Optimisé (DP): Efficace pour tous les datasets, garantit aussi l'optimalité\n")
    
    print(f"\nRésultats sauvegardés dans: {output_file}")

def generate_summary_report(results, output_dir):
    """
    Génère un rapport de synthèse détaillé
    
    Args:
        results: Résultats de la comparaison
        output_dir: Dossier de sortie
    """
    output_file = Path(output_dir) / 'summary_report.txt'
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("RAPPORT DE SYNTHÈSE - OPTIMISATION D'INVESTISSEMENT\n")
        f.write("="*60 + "\n\n")
        
        for dataset_name, dataset_results in results.items():
            f.write(f"DATASET: {dataset_name}\n")
            f.write("-" * 30 + "\n")
            f.write(f"Nombre d'actions: {dataset_results['num_actions']}\n")
            f.write(f"Fichier: {dataset_results['file_path']}\n\n")
            
            # Résultats force brute
            if 'bruteforce' in dataset_results and 'error' not in dataset_results['bruteforce']:
                bf_result = dataset_results['bruteforce']
                if 'skipped' not in bf_result:
                    f.write(f"Force brute:\n")
                    f.write(f"  - Temps: {bf_result['time']:.4f}s\n")
                    f.write(f"  - Profit: {bf_result['profit']:,.0f}€\n")
                    f.write(f"  - Coût: {bf_result['cost']:,.0f}€\n")
                    f.write(f"  - Actions sélectionnées: {bf_result['num_shares']}\n\n")
                else:
                    f.write(f"Force brute: {bf_result['skipped']}\n\n")
            
            # Résultats optimisé
            if 'optimized' in dataset_results and 'error' not in dataset_results['optimized']:
                opt_result = dataset_results['optimized']
                f.write(f"Optimisé (DP):\n")
                f.write(f"  - Temps: {opt_result['time']:.4f}s\n")
                f.write(f"  - Profit: {opt_result['profit']:,.0f}€\n")
                f.write(f"  - Coût: {opt_result['cost']:,.0f}€\n")
                f.write(f"  - Actions sélectionnées: {opt_result['num_shares']}\n\n")
            
            f.write("\n")
    
    print(f"Rapport de synthèse généré: {output_file}")
