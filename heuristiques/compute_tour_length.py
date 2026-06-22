

def compute_tour_length(tour: list[int], matrix: list[list[float]]) -> float:

# Calcule la longueur totale d'une tournée.

    total_distance = 0.0
    n = len(tour)

    for i in range(n - 1):
        total_distance += matrix[tour[i]][tour[i + 1]]

    # Retour à la ville de départ
    total_distance += matrix[tour[-1]][tour[0]]

    return total_distance