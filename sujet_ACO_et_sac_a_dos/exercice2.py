
import random

# Donnees des modules
credits = [8, 5, 2, 7, 4]
heures = [24, 20, 30, 40, 12]

capacite = 50

# Parametres ACO
alpha = 2
beta = 2
tau0 = 2

Q = 1
rho = 0.1

nombre_fourmis = 20
iterations = 100


# Distance entre deux modules
def distance(i, j):

    return abs(
        heures[i] / credits[i] -
        heures[j] / credits[j]
    ) + 1


# Choisir un module
def choisir_module(dernier, candidats, pheromones):

    choix = []
    probabilites = []

    for j in candidats:

        if dernier == -1:

            # Premier choix
            eta = credits[j] / heures[j]

        else:

            eta = 1 / distance(dernier, j)

        valeur = (
            pheromones[dernier][j] ** alpha
            if dernier != -1 else tau0 ** alpha
        ) * (eta ** beta)

        choix.append(j)
        probabilites.append(valeur)

    total = sum(probabilites)

    probabilites = [p / total for p in probabilites]

    module = random.choices(
        choix, weights=probabilites
    )[0]

    return module


# Algorithme ACO
def ACO():

    # Initialisation des pheromones
    pheromones = [
        [tau0 for j in range(5)]
        for i in range(5)
    ]

    meilleure_solution = []
    meilleur_credit = 0

    for iteration in range(iterations):

        solutions = []

        # Construction des solutions par les fourmis
        for k in range(nombre_fourmis):

            solution = []

            poids_total = 0
            credit_total = 0

            dernier = -1

            candidats = [0, 1, 2, 3, 4]

            while len(candidats) > 0:

                possibles = []

                # Verifier la capacite
                for j in candidats:

                    if poids_total + heures[j] <= capacite:

                        possibles.append(j)

                if len(possibles) == 0:
                    break

                # Choisir un module
                module = choisir_module(
                    dernier,
                    possibles,
                    pheromones
                )

                solution.append(module)

                poids_total += heures[module]
                credit_total += credits[module]

                candidats.remove(module)

                dernier = module

            solutions.append((solution, credit_total))

            # Garder la meilleure solution
            if credit_total > meilleur_credit:

                meilleur_credit = credit_total
                meilleure_solution = solution[:]

        # Evaporation des pheromones
        for i in range(5):
            for j in range(5):

                pheromones[i][j] *= (1 - rho)

        # Depot des pheromones
        for solution, valeur in solutions:

            quantite = Q * valeur

            for i in range(len(solution) - 1):

                a = solution[i]
                b = solution[i + 1]

                pheromones[a][b] += quantite

    return meilleure_solution, meilleur_credit


# Execution de l'algorithme
solution, resultat = ACO()

# Calcul du nombre total d'heures
total_heures = 0

for i in solution:

    total_heures += heures[i]

# Affichage des resultats
print("Meilleure solution :")

for i in solution:

    print("Module", i + 1)

print("Total des heures :", total_heures)

print("Total des credits :", resultat)
