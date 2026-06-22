import random

City = tuple[float, float]

def generate_cities(n: int, x: float, y: float, seed: int = None) -> list[City]:

    if seed is not None:
        random.seed(seed)


        cities = []

        for _ in range(n):

            x = random.uniform(0, 100)
            y = random.uniform(0, 100)

            cities.append((x, y))

        return cities