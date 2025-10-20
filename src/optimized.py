import time
from .utils import format_output

def dynamic_programming(shares, max_budget):
    """
    Résout le problème du sac à dos avec programmation dynamique
    
    Args:
        shares: Liste des actions disponibles
        max_budget: Budget maximum disponible
        
    Returns:
        tuple: (actions_sélectionnées, coût_total, profit_total)
    """
    n = len(shares)
    
    # Tableau de programmation dynamique
    # dp[i][w] = profit maximum pour les i premières actions avec un budget w
    dp = [[0] * (max_budget + 1) for _ in range(n + 1)]
    
    # Tableau pour garder une trace des actions sélectionnées
    keep = [[0] * (max_budget + 1) for _ in range(n + 1)]
    
    # Remplissage du tableau dp
    for i in range(1, n + 1):
        cost = shares[i-1]['cost']
        profit = shares[i-1]['profit']
        
        for w in range(max_budget + 1):
            if cost <= w and dp[i-1][w - cost] + profit > dp[i-1][w]:
                dp[i][w] = dp[i-1][w - cost] + profit
                keep[i][w] = 1
            else:
                dp[i][w] = dp[i-1][w]
                keep[i][w] = 0
    
    # Récupération des actions sélectionnées
    w = max_budget
    selected = []
    total_cost = 0
    
    for i in range(n, 0, -1):
        if keep[i][w] == 1:
            selected.append(shares[i-1])
            w -= shares[i-1]['cost']
            total_cost += shares[i-1]['cost']
    
    return selected, total_cost, dp[n][max_budget]

def run_optimized(file_path, max_budget=500000):
    """
    Exécute l'algorithme optimisé et retourne les résultats
    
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
    
    print("\nRecherche de la meilleure combinaison (programmation dynamique)...")
    start_time = time.time()
    selected_shares, total_cost, total_profit = dynamic_programming(shares, max_budget)
    end_time = time.time()
    
    print("\n" + "="*50)
    print("MEILLEURE COMBINAISON TROUVÉE (OPTIMISÉ)")
    print("="*50)
    print(format_output(selected_shares, total_cost, total_profit))
    print(f"\nTemps d'exécution: {end_time - start_time:.4f} secondes")
    
    return {
        'algorithm': 'Optimisé (DP)',
        'combination': selected_shares,
        'cost': total_cost,
        'profit': total_profit,
        'time': end_time - start_time,
        'num_shares': len(selected_shares)
    }
