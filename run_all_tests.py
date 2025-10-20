import os
import sys
import subprocess
from pathlib import Path

def print_header(title):
    """Affiche un en-tête stylisé"""
    print("\n" + "="*80)
    print(f"{title:^80}")
    print("="*80 + "\n")

def run_command(command, cwd=None):
    """Exécute une commande et affiche la sortie en temps réel"""
    print(f"Exécution de : {command}")
    process = subprocess.Popen(
        command,
        shell=True,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding='utf-8',
        errors='replace'
    )
    
    # Afficher la sortie en temps réel
    while True:
        output = process.stdout.readline()
        if output == '' and process.poll() is not None:
            break
        if output:
            print(output.strip())
    
    return process.poll()

def main():
    # Définir les chemins
    base_dir = Path(__file__).parent
    dataset_dir = base_dir / 'dataset'
    tests_dir = base_dir / 'tests'
    
    # 1. Générer les jeux de données
    print_header("GÉNÉRATION DES JEUX DE DONNÉES")
    generate_script = dataset_dir / 'generate_datasets.py'
    if generate_script.exists():
        run_command(f'python "{generate_script}"', cwd=dataset_dir)
    else:
        print(f"Erreur: Impossible de trouver le script {generate_script}")
        return 1
    
    # 2. Exécuter les tests de performance
    print_header("EXÉCUTION DES TESTS DE PERFORMANCE")
    performance_script = tests_dir / 'performance_test.py'
    if performance_script.exists():
        run_command(f'python "{performance_script}"', cwd=base_dir)
    else:
        print(f"Erreur: Impossible de trouver le script {performance_script}")
        return 1
    
    # 3. Générer les visualisations
    print_header("GÉNÉRATION DES VISUALISATIONS")
    visualize_script = tests_dir / 'visualize_results.py'
    if visualize_script.exists():
        # Installer les dépendances nécessaires si elles ne sont pas déjà installées
        try:
            import matplotlib
            import pandas
        except ImportError:
            print("Installation des dépendances requises...")
            run_command('pip install matplotlib pandas')
        
        run_command(f'python "{visualize_script}"', cwd=base_dir)
    else:
        print(f"Erreur: Impossible de trouver le script {visualize_script}")
        return 1
    
    print_header("TESTS TERMINÉS AVEC SUCCÈS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
