
import random

# =====================================
# 1. Donnees du probleme
# =====================================

villes = ["A", "B", "C", "D", "E"]

distances = [
    [0,  2,  9, 10, 7],
    [2,  0,  6,  4, 3],
    [9,  6,  0,  8, 5],
    [10, 4,  8,  0, 6],
    [7,  3,  5,  6, 0]
]

# Choisir la ville de depart (son indice)
ville_depart = 2

# =====================================
# 2. Parametres
# =====================================

taille_population = 6
nb_generations = 20
prob_croisement = 0.8
prob_mutation = 0.01

# =====================================
# 3. Calculer le cout
# =====================================

def calculer_cout(chromosome):

    cout = 0

    for i in range(len(chromosome)-1):

        cout += distances[chromosome[i]][chromosome[i+1]]

    # Retour vers la ville de depart
    cout += distances[chromosome[-1]][chromosome[0]]

    return cout


# =====================================
# 4. Calculer la fonction d'adaptation
# =====================================

def calculer_fitness(chromosome):

    cout = calculer_cout(chromosome)

    return 1 / cout


# =====================================
# 5. Creer la population initiale
# =====================================

population = []

autres_villes = []

for i in range(len(villes)):

    if i != ville_depart:
        autres_villes.append(i)

for i in range(taille_population):

    chromosome = [ville_depart] + random.sample(
        autres_villes,
        len(autres_villes)
    )

    population.append(chromosome)


# =====================================
# 6. Selection par roulette
# =====================================

def selection_roulette(population):

    fitness = []

    for chromosome in population:

        fitness.append(calculer_fitness(chromosome))

    parent = random.choices(
        population,
        weights=fitness,
        k=1
    )[0]

    return parent.copy()


# =====================================
# 7. Croisement simple a un point
# =====================================

def croisement(parent1, parent2):

    n = len(parent1)

    point = random.randint(1, n-1)

    enfant = parent1[:point]

    for ville in parent2:

        if ville not in enfant:

            enfant.append(ville)

    return enfant


# =====================================
# 8. Mutation
# =====================================

def mutation(chromosome):

    if random.random() < prob_mutation:

        i, j = random.sample(
            range(1, len(chromosome)),
            2
        )

        chromosome[i], chromosome[j] = chromosome[j], chromosome[i]

    return chromosome


# =====================================
# 9. Algorithme genetique
# =====================================

meilleure_solution = None
meilleur_cout = float("inf")

for generation in range(nb_generations):

    # Chercher le meilleur individu
    for chromosome in population:

        cout = calculer_cout(chromosome)

        if cout < meilleur_cout:

            meilleur_cout = cout
            meilleure_solution = chromosome.copy()

    # Nouvelle population
    nouvelle_population = []

    # Elitisme
    nouvelle_population.append(meilleure_solution.copy())

    # Creer les autres individus
    while len(nouvelle_population) < taille_population:

        parent1 = selection_roulette(population)
        parent2 = selection_roulette(population)

        # Croisement
        if random.random() < prob_croisement:

            enfant = croisement(parent1, parent2)

        else:

            enfant = parent1.copy()

        # Mutation
        enfant = mutation(enfant)

        nouvelle_population.append(enfant)

    # Remplacer l'ancienne population
    population = nouvelle_population

    print("Generation", generation+1,
          "- Meilleur cout :", meilleur_cout)


# =====================================
# 10. Affichage du resultat
# =====================================

print("\n===== RESULTAT FINAL =====")

print("Ville de depart :", villes[ville_depart])

print("Meilleur chemin :")

for ville in meilleure_solution:

    print(villes[ville], end=" -> ")

print(villes[meilleure_solution[0]])

print("Cout minimal :", meilleur_cout)

print("Fitness :", 1 / meilleur_cout)
