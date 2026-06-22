import time
from data.distance_matrix import build_distance_matrix
from data.city_generator import generate_cities
from .compute_tour_length import compute_tour_length

# Heuristique du Plus Proche Voisin (Nearest Neighbor).
def nearest_neighbor(matrix: list[list[float]],start_city: int = 0) -> tuple[list[int], float, float]:

    start_time = time.perf_counter()

    n = len(matrix)

    visited = [False] * n
    visited[start_city] = True

    tour = [start_city]
    current_city = start_city

    for _ in range(n - 1):

        nearest_city = None
        min_distance = float("inf")

        # Recherche de la ville non visitée la plus proche
        for city in range(n):

            if not visited[city]:

                distance = matrix[current_city][city]

                if distance < min_distance:
                    min_distance = distance
                    nearest_city = city

        tour.append(nearest_city)
        visited[nearest_city] = True
        current_city = nearest_city

    tour_length = compute_tour_length(tour,matrix)

    execution_time = time.perf_counter() - start_time

    return tour, tour_length, execution_time