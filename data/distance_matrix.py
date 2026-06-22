import math

City = tuple[float, float]

def euclidean_distance(city1: City, city2: City) -> float:
    
    return math.sqrt(
        (city1[0] - city2[0]) ** 2 +
        (city1[1] - city2[1]) ** 2
    )

def build_distance_matrix(cities: list[City]) -> list[list[float]]:

    n = len(cities)

    matrix = [[0.0 for _ in range(n)]
              for _ in range(n)]

    for i in range(n):

        for j in range(i + 1, n):

            distance = euclidean_distance(cities[i],cities[j])

            matrix[i][j] = distance
            matrix[j][i] = distance

    return matrix