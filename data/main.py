import city_generator
import distance_matrix


def main():


    cities = city_generator.generate_cities(10,0,0,seed=1)

    matrix = distance_matrix.build_distance_matrix(cities)

    print("Liste des villes :\n")

    for i, city in enumerate(cities):
        print(f"Ville {i} : {city}")

    print("\nMatrice des distances :\n" )
    for row in matrix:
        print(row)

main()
