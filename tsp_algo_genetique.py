
import random

# ==========================================
# 1. Donnees du probleme
# ==========================================

distances = [
    [0,  2,  9, 10,  7],
    [2,  0,  6,  4,  3],
    [9,  6,  0,  8,  5],
    [10, 4,  8,  0,  6],
    [7,  3,  5,  6,  0]
]

villes = ["A", "B", "C", "D", "E"]

# ==========================================
# 2. Parametres
# ==========================================

taille_population = 6
nb_iterations = 10
prob_croisement = 0.8
prob_mutation = 0.01

# ==========================================
# 3. Calculer le cout
# ==========================================

def calculer_cout(chromosome):

    cout = 0

    for i in range(len(chromosome) - 1):
        cout += distances[chromosome[i]][chromosome[i+1]]

    cout += distances[chromosome[-1]][chromosome[0]]

    return cout

# ==========================================
# 4. Calculer la fitness
# ==========================================

def calculer_fitness(chromosome):

    return 1 / calculer_cout(chromosome)

# ==========================================
# 5. Afficher un chromosome
# ==========================================

def afficher_chromosome(chromosome):

    resultat = []

    for ville in chromosome:
        resultat.append(villes[ville])

    resultat.append(villes[chromosome[0]])

    return " -> ".join(resultat)

# ==========================================
# 6. Population initiale
# ==========================================
ville_depart = 2
population = []

for i in range(taille_population):

    autres_villes = [0, 1, 3, 4]

    random.shuffle(autres_villes)

    chromosome = [ville_depart] + autres_villes

    population.append(chromosome)

# ==========================================
# 7. Algorithme genetique
# ==========================================

meilleur_chromosome = None
meilleur_cout = float("inf")

for iteration in range(nb_iterations):

    fitness = []

    for chromosome in population:
        fitness.append(calculer_fitness(chromosome))

    nouvelle_population = []

    while len(nouvelle_population) < taille_population:

        # Selection par roulette
        parent1 = random.choices(population, weights=fitness, k=1)[0]
        parent2 = random.choices(population, weights=fitness, k=1)[0]

        # Croisement simple
        if random.random() < prob_croisement:

            point = random.randint(1, len(parent1) - 2)

            enfant1 = parent1[:point+1]
            enfant2 = parent2[:point+1]

            for v in parent2:
                if v not in enfant1:
                    enfant1.append(v)

            for v in parent1:
                if v not in enfant2:
                    enfant2.append(v)

        else:
            enfant1 = parent1.copy()
            enfant2 = parent2.copy()

        # Mutation SWAP
        if random.random() < prob_mutation:

            i = random.randint(1, len(enfant1) - 1)
            j = random.randint(1, len(enfant1) - 1)

            enfant1[i], enfant1[j] = enfant1[j], enfant1[i]

        if random.random() < prob_mutation:

            i = random.randint(1, len(enfant2) - 1)
            j = random.randint(1, len(enfant2) - 1)

            enfant2[i], enfant2[j] = enfant2[j], enfant2[i]

        nouvelle_population.append(enfant1)

        if len(nouvelle_population) < taille_population:
            nouvelle_population.append(enfant2)

    population = nouvelle_population

    # Mise a jour du meilleur chromosome
    for chromosome in population:

        cout = calculer_cout(chromosome)

        if cout < meilleur_cout:

            meilleur_chromosome = chromosome.copy()
            meilleur_cout = cout

    # Affichage
    print("\nIteration :", iteration + 1)
    print("Meilleur chromosome :", afficher_chromosome(meilleur_chromosome))
    print("Meilleur cout :", meilleur_cout)

# ==========================================
# 8. Resultat final
# ==========================================

print("\n========== RESULTAT FINAL ==========")

print("Meilleur chromosome :", afficher_chromosome(meilleur_chromosome))
print("Meilleur cout :", meilleur_cout)
