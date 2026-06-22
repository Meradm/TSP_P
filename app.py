from data.city_generator import generate_cities
from data.distance_matrix import build_distance_matrix
from heuristiques.nearest_neighbor import nearest_neighbor
from heuristiques.two_opt import two_opt

nb_cities = [10, 20, 50, 100]

for n in nb_cities:

    cities = generate_cities(n,0,0,seed=1)
    matrix = build_distance_matrix(cities)

    print("\nNombres de villes :", n)

    # Solution initiale
    nn_tour, nn_length, nn_time = nearest_neighbor(matrix)

    print("\n\tNearest Neighbor")
    print(f"\t\tDistance : {nn_length:.2f}")
    print(f"\t\tTemps : {nn_time:.6f} s")

    # Amélioration 2-opt
    opt_tour, opt_length, opt_time = two_opt(nn_tour, matrix)

    print("\n\t2-opt")
    print(f"\t\tDistance : {opt_length:.2f}")
    print(f"\t\tTemps : {opt_time:.6f} s")

    gain = ( (nn_length - opt_length) / nn_length) * 100

    print(f"\tGain de distance : {gain:.2f}%")