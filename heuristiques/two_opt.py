import time
from .compute_tour_length import compute_tour_length

def two_opt_swap(tour, i, k):

    new_tour = (tour[:i] + tour[i:k + 1][::-1] + tour[k + 1:])

    return new_tour

def two_opt(initial_tour, matrix):

    start_time = time.perf_counter()

    best_tour = initial_tour.copy()

    best_distance = compute_tour_length(best_tour, matrix)

    improved = True

    iteration = 0

    maxiteration = 5*len(best_tour)

    while improved and iteration <= maxiteration:

        iteration += 1

        improved = False

        n = len(best_tour)

        # Recherche de deux arêtes à échanger
        for i in range(1, n - 2):

            for k in range(i + 1, n - 1):

                new_tour = two_opt_swap(best_tour, i,k)

                new_distance = compute_tour_length(new_tour, matrix)

                # Amélioration trouvée
                if new_distance < best_distance:

                    best_tour = new_tour
                    best_distance = new_distance

                    improved = True

                    break

            if improved:
                break

    execution_time = (time.perf_counter() - start_time)

    return (best_tour, best_distance, execution_time)