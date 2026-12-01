
import random

# Donnees des modules
credits = [8, 5, 2, 7, 4]
heures = [24, 20, 30, 40, 12]
capacite = 50

# Parametres de l'algorithme ACO
nombre_fourmis = 20
nombre_iterations = 100
alpha = 1
beta = 2
taux_evaporation = 0.5
Q = 0.01
pheromone_initiale = 0.1

# Pour obtenir les memes resultats a chaque execution
random.seed(42)


# Calculer les probabilites de choix des modules
def calculer_probabilites(candidats, pheromones):

    valeurs = []

    for module in candidats:
        heuristique = credits[module] / heures[module]
        valeur = (pheromones[module] ** alpha) * (heuristique ** beta)
        valeurs.append(valeur)

    somme = sum(valeurs)

    probabilites = []
    for valeur in valeurs:
        probabilites.append(valeur / somme)

    return probabilites


# Une fourmi construit une solution
def construire_solution(pheromones):

    solution = []
    heures_total = 0
    credits_total = 0

    candidats = [0, 1, 2, 3, 4]

    while len(candidats) > 0:

        modules_possibles = []

        for module in candidats:
            if heures_total + heures[module] <= capacite:
                modules_possibles.append(module)

        if len(modules_possibles) == 0:
            break

        probabilites = calculer_probabilites(
            modules_possibles, pheromones
        )

        module_choisi = random.choices(
            modules_possibles, weights=probabilites
        )[0]

        solution.append(module_choisi)

        heures_total = heures_total + heures[module_choisi]
        credits_total = credits_total + credits[module_choisi]

        candidats.remove(module_choisi)

    return solution, heures_total, credits_total


# Mise a jour des pheromones
def mettre_a_jour_pheromones(pheromones, solutions):

    # Evaporation
    for i in range(len(pheromones)):
        pheromones[i] = pheromones[i] * (1 - taux_evaporation)

    # Depot
    for solution, heures_total, credits_total in solutions:

        quantite = Q * credits_total

        for module in solution:
            pheromones[module] = pheromones[module] + quantite


# Algorithme principal ACO
def ACO():

    pheromones = [pheromone_initiale] * len(credits)

    meilleure_solution = []
    meilleures_heures = 0
    meilleurs_credits = 0

    for iteration in range(nombre_iterations):

        solutions = []

        for fourmi in range(nombre_fourmis):

            solution, heures_total, credits_total = construire_solution(
                pheromones
            )

            solutions.append((solution, heures_total, credits_total))

            if credits_total > meilleurs_credits:
                meilleurs_credits = credits_total
                meilleures_heures = heures_total
                meilleure_solution = solution[:]

        mettre_a_jour_pheromones(pheromones, solutions)

    return meilleure_solution, meilleures_heures, meilleurs_credits


# Execution de l'algorithme
solution, total_heures, total_credits = ACO()

# Transformer la solution en vecteur binaire
solution_binaire = [0] * len(credits)

for module in solution:
    solution_binaire[module] = 1

# Afficher les resultats
print("Meilleure solution trouvee :")

for module in solution:
    print("Module", module + 1)

print("Vecteur de solution :", solution_binaire)
print("Total des heures :", total_heures)
print("Total des credits :", total_credits)
