import time
from itertools import combinations
from .utils import format_output

def calculate_profit(combination):
    """
    Calcule le coût total et le profit total d'une combinaison d'actions
    
    Args:
        combination: Tuple d'actions
        
    Returns:
        tuple: (coût_total, profit_total)
    """
    total_cost = sum(share['cost'] for share in combination)
    total_profit = sum(share['profit'] for share in combination)
    return total_cost, total_profit

def brute_force(shares, max_budget):
    """
    Trouve la combinaison optimale d'actions en utilisant la force brute
    
    Args:
        shares: Liste des actions disponibles
        max_budget: Budget maximum disponible
        
    Returns:
        tuple: (meilleure_combinaison, coût_total, profit_total)
    """
    best_combination = []
    best_profit = 0
    best_cost = 0
    
    # On essaie toutes les tailles de combinaisons possibles
    for r in range(1, len(shares) + 1):
        # On génère toutes les combinaisons possibles de taille r
        for combination in combinations(shares, r):
            cost, profit = calculate_profit(combination)
            
            # Si la combinaison est valide et donne un meilleur profit
            if cost <= max_budget and profit > best_profit:
                best_combination = combination
                best_profit = profit
                best_cost = cost
    
    return best_combination, best_cost, best_profit

def run_bruteforce(file_path, max_budget=500000):
    """
    Exécute l'algorithme de force brute et retourne les résultats
    
    Args:
        file_path: Chemin vers le fichier de données
        max_budget: Budget maximum (défaut: 500000)
        
    Returns:
        dict: Résultats de l'exécution
    """
    from .utils import load_shares
    
    print("Chargement des données...")
    shares = load_shares(file_path)
    print(f"{len(shares)} actions chargées avec succès.")
    
    print("\nRecherche de la meilleure combinaison (force brute)...")
    start_time = time.time()
    best_combination, best_cost, best_profit = brute_force(shares, max_budget)
    end_time = time.time()
    
    print("\n" + "="*50)
    print("MEILLEURE COMBINAISON TROUVÉE (FORCE BRUTE)")
    print("="*50)
    print(format_output(best_combination, best_cost, best_profit))
    print(f"\nTemps d'exécution: {end_time - start_time:.4f} secondes")
    
    return {
        'algorithm': 'Force brute',
        'combination': best_combination,
        'cost': best_cost,
        'profit': best_profit,
        'time': end_time - start_time,
        'num_shares': len(best_combination)
    }
