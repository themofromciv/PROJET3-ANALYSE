import csv
from pathlib import Path

def load_shares(file_path):
    """
    Charge les actions depuis un fichier CSV
    
    Args:
        file_path (str): Chemin vers le fichier CSV
        
    Returns:
        list: Liste des actions avec id, cost et profit
    """
    shares = []
    with open(file_path, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                cost = int(float(row['cost']))
                profit_pct = float(row['profit_pct'])
                # On ne garde que les actions avec un coût et un profit positifs
                if cost > 0 and profit_pct > 0:
                    shares.append({
                        'id': row['id'],
                        'cost': cost,
                        'profit': int(cost * profit_pct)  # Profit en entier pour la précision
                    })
            except (ValueError, KeyError) as e:
                print(f"Erreur lors du chargement de la ligne: {row}")
    return shares

def format_output(combination, cost, profit):
    """
    Formate la sortie pour l'affichage
    
    Args:
        combination: Liste des actions sélectionnées
        cost: Coût total
        profit: Profit total
        
    Returns:
        str: Sortie formatée
    """
    output = []
    for share in sorted(combination, key=lambda x: x['id']):
        profit_pct = share['profit'] / share['cost'] if share['cost'] > 0 else 0
        output.append(f"{share['id']} {share['cost']:,.0f}€ ({profit_pct:.1%})")
    
    output.append("\n" + "="*50)
    output.append(f"Coût total: {cost:,.2f}€")
    output.append(f"Profit total après 2 ans: {profit:,.2f}€")
    output.append("="*50)
    
    return "\n".join(output)

def save_results(results, output_file):
    """
    Sauvegarde les résultats dans un fichier
    
    Args:
        results: Dictionnaire des résultats
        output_file: Chemin du fichier de sortie
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("RÉSULTATS DE L'ANALYSE D'INVESTISSEMENT\n")
        f.write("="*50 + "\n\n")
        
        for key, value in results.items():
            f.write(f"{key}: {value}\n")
        
        f.write("\n" + "="*50 + "\n")
