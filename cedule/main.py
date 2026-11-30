import random

random.seed(42)   # pour obtenir toujours le même résultat (enlever cette ligne pour varier)

# ==============================
# 1. Données du problème
# ==============================
capacites = [20, 15, 35, 40, 15, 15, 10]   # capacité de chaque unité (MW)
demandes = [80, 90, 65, 70]                # demande de chaque intervalle (MW)
capacite_totale = 150                      # somme des capacités

# Maintenances possibles pour chaque unité (1 = en maintenance)
possibles = [
    ["1100", "0110", "0011"],              # unité 1
    ["1100", "0110", "0011"],              # unité 2
    ["1000", "0100", "0010", "0001"],      # unité 3
    ["1000", "0100", "0010", "0001"],      # unité 4
    ["1000", "0100", "0010", "0001"],      # unité 5
    ["1000", "0100", "0010", "0001"],      # unité 6
    ["1000", "0100", "0010", "0001"],      # unité 7
]

# Paramètres de l'algorithme
taille_population = 50
nb_generations = 100
proba_croisement = 0.8
proba_mutation = 0.3


# ==============================
# 2. Calcul de la réserve et de la fitness
# ==============================
def calculer_reserves(chromosome):
    reserves = []
    for t in range(4):                      # pour chaque intervalle
        puissance_perdue = 0
        for u in range(7):                  # pour chaque unité
            if chromosome[u][t] == "1":     # l'unité est en maintenance
                puissance_perdue = puissance_perdue + capacites[u]
        reserve = capacite_totale - puissance_perdue - demandes[t]
        reserves.append(reserve)
    return reserves


def fitness(chromosome):
    reserves = calculer_reserves(chromosome)
    plus_petite = min(reserves)
    if plus_petite < 0:                     # réserve négative -> performance 0
        return 0
    return plus_petite


# ==============================
# 3. Création d'un chromosome au hasard
# ==============================
def creer_chromosome():
    chromosome = []
    for options in possibles:
        chromosome.append(random.choice(options))
    return chromosome


# ==============================
# 4. Sélection par loterie (roulette)
# ==============================
def selection_loterie(population, scores):
    total = sum(scores)
    if total == 0:                          # cas où tous les scores sont 0
        return random.choice(population)

    tirage = random.uniform(0, total)       # on "lance la roulette"
    cumul = 0
    for i in range(len(population)):
        cumul = cumul + scores[i]
        if cumul >= tirage:
            return population[i]
    return population[-1]


# ==============================
# 5. Croisement (entre deux gènes)
# ==============================
def croisement(parent1, parent2):
    point = random.randint(1, 6)
    enfant1 = parent1[:point] + parent2[point:]
    enfant2 = parent2[:point] + parent1[point:]
    return enfant1, enfant2


# ==============================
# 6. Mutation par inversion
# ==============================
def mutation_inversion(chromosome):
    chromosome = chromosome[:]              # on travaille sur une copie

    # On choisit un groupe : unités 1-2 (positions 0 à 1) ou unités 3-7 (positions 2 à 6)
    # (on inverse dans un groupe pour que les gènes restent valides)
    if random.random() < 0.5:
        debut = 0
        fin = 1
    else:
        debut = 2
        fin = 6

    # Deux points de coupure différents dans le groupe
    i, j = random.sample(range(debut, fin + 1), 2)
    if i > j:
        i, j = j, i

    # On inverse les gènes entre i et j
    partie = chromosome[i:j + 1]
    partie.reverse()
    chromosome[i:j + 1] = partie

    return chromosome


# ==============================
# 7. Algorithme génétique
# ==============================
# Population de départ
population = []
for _ in range(taille_population):
    population.append(creer_chromosome())

meilleur = population[0]

for generation in range(nb_generations):

    # Calculer la fitness de chaque chromosome
    scores = []
    for chromosome in population:
        scores.append(fitness(chromosome))

    # Garder en mémoire le meilleur chromosome trouvé
    for i in range(taille_population):
        if scores[i] > fitness(meilleur):
            meilleur = population[i][:]

    if generation % 10 == 0:
        print("Génération", generation, ": meilleure fitness =", fitness(meilleur))

    # Nouvelle population : on commence par copier le meilleur (élitisme)
    nouvelle_population = [meilleur[:]]

    while len(nouvelle_population) < taille_population:
        # Sélection par loterie de deux parents
        parent1 = selection_loterie(population, scores)
        parent2 = selection_loterie(population, scores)

        # Croisement
        if random.random() < proba_croisement:
            enfant1, enfant2 = croisement(parent1, parent2)
        else:
            enfant1 = parent1[:]
            enfant2 = parent2[:]

        # Mutation par inversion
        if random.random() < proba_mutation:
            enfant1 = mutation_inversion(enfant1)
        if random.random() < proba_mutation:
            enfant2 = mutation_inversion(enfant2)

        nouvelle_population.append(enfant1)
        nouvelle_population.append(enfant2)

    population = nouvelle_population[:taille_population]

# Vérifier aussi la dernière population
for chromosome in population:
    if fitness(chromosome) > fitness(meilleur):
        meilleur = chromosome[:]


# ==============================
# 8. Résultat
# ==============================
print()
print("Meilleure cédule :")
for u in range(7):
    print("Unité", u + 1, ":", meilleur[u])

print()
print("Réserves :", calculer_reserves(meilleur))
print("Performance :", fitness(meilleur), "MW")