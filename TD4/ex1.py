population = ["10001", "11100", "00011", "01110"]
adaptation = [20, 10, 5, 15]
pm = 0.01
pc = 0.1


def est_instance(chaine, schema):
    return all(s == "*" or s == c for c, s in zip(chaine, schema))


def ordre(schema):
    return sum(1 for s in schema if s != "*")


def longueur_utile(schema):
    positions = [i for i, s in enumerate(schema) if s != "*"]
    return positions[-1] - positions[0]


def nombre_attendu(schema):
    l = len(schema)
    f_moy = sum(adaptation) / len(adaptation)
    instances = [i for i, c in enumerate(population) if est_instance(c, schema)]
    m = len(instances)
    if m == 0:
        return 0.0
    f_h = sum(adaptation[i] for i in instances) / m
    delta = longueur_utile(schema)
    o = ordre(schema)
    return m * f_h / f_moy * (1 - pc * delta / (l - 1) - o * pm)


if __name__ == "__main__":
    for h in ["1****", "0**10"]:
        print(h, round(nombre_attendu(h), 4))
