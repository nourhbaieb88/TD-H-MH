
import random

# Distances entre les villes A, B, C et D
distances = [
    [0, 6, 5, 8],
    [6, 0, 4, 4],
    [5, 4, 0, 5],
    [8, 4, 5, 0]
]

villes = ["A", "B", "C", "D"]

# Parametres de l'algorithme
Q = 20
rho = 0.1
nombre_fourmis = 10
iterations = 100


# Fonction pour choisir la ville suivante
def choisir_ville(ville, visites, pheromones, alpha, beta):

    choix = []
    probabilites = []

    for j in range(4):

        if j not in visites:

            valeur = (pheromones[ville][j] ** alpha) * \
                     ((1 / distances[ville][j]) ** beta)

            choix.append(j)
            probabilites.append(valeur)

    total = sum(probabilites)

    probabilites = [p / total for p in probabilites]

    suivante = random.choices(
        choix, weights=probabilites
    )[0]

    return suivante


# Fonction pour calculer la distance totale
def calcul_distance(chemin):

    total = 0

    for i in range(len(chemin) - 1):

        total += distances[chemin[i]][chemin[i + 1]]

    # Retour a la ville de depart
    total += distances[chemin[-1]][chemin[0]]

    return total


# Algorithme ACO
def ACO(alpha, beta):

    # Initialisation des pheromones
    pheromones = [[1 for j in range(4)] for i in range(4)]

    meilleur_chemin = []
    meilleure_distance = float("inf")

    for iteration in range(iterations):

        chemins = []

        # Chaque fourmi construit un chemin
        for k in range(nombre_fourmis):

            depart = random.randint(0, 3)

            chemin = [depart]

            while len(chemin) < 4:

                derniere_ville = chemin[-1]

                suivante = choisir_ville(
                    derniere_ville,
                    chemin,
                    pheromones,
                    alpha,
                    beta
                )

                chemin.append(suivante)

            distance = calcul_distance(chemin)

            chemins.append((chemin, distance))

            # Garder le meilleur chemin
            if distance < meilleure_distance:

                meilleure_distance = distance
                meilleur_chemin = chemin[:]

        # Evaporation des pheromones
        for i in range(4):
            for j in range(4):

                pheromones[i][j] *= (1 - rho)

        # Depot des pheromones
        for chemin, distance in chemins:

            quantite = Q / distance

            for i in range(4):

                a = chemin[i]
                b = chemin[(i + 1) % 4]

                pheromones[a][b] += quantite
                pheromones[b][a] += quantite

    return meilleur_chemin, meilleure_distance


# Tester les trois configurations
configurations = [
    (1, 1),
    (1, 5),
    (5, 1)
]

for alpha, beta in configurations:

    chemin, distance = ACO(alpha, beta)

    resultat = [villes[i] for i in chemin]

    resultat.append(resultat[0])

    print("\nAlpha =", alpha, "Beta =", beta)

    print("Meilleur chemin :", resultat)

    print("Distance totale :", distance)
