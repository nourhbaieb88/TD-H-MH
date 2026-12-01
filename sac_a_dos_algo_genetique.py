
import random

# =====================================
# 1. Donnees du probleme
# =====================================

poids = [2, 3, 4, 5, 3]
valeurs = [6, 5, 8, 9, 7]

capacite = 10
nb_objets = len(poids)

# =====================================
# 2. Parametres
# =====================================

taille_population = 6
nb_generations = 20

prob_croisement = 0.8
prob_mutation = 0.01

# =====================================
# 3. Calculer le poids
# =====================================

def calculer_poids(chromosome):

    total = 0

    for i in range(nb_objets):
        total += chromosome[i] * poids[i]

    return total

# =====================================
# 4. Calculer la valeur
# =====================================

def calculer_valeur(chromosome):

    total = 0

    for i in range(nb_objets):
        total += chromosome[i] * valeurs[i]

    return total

# =====================================
# 5. Population initiale
# =====================================

population = []

while len(population) < taille_population:

    chromosome = []

    for i in range(nb_objets):
        chromosome.append(random.randint(0, 1))

    if calculer_poids(chromosome) <= capacite:
        population.append(chromosome)

# =====================================
# 6. Calculer la fitness
# =====================================

def calculer_fitness(chromosome):

    return calculer_valeur(chromosome)

# =====================================
# 7. Algorithme genetique
# =====================================

meilleur_chromosome = None
meilleure_valeur = -1

for generation in range(nb_generations):

    # Calculer les fitness
    fitness = []

    for chromosome in population:
        fitness.append(calculer_fitness(chromosome))

    nouvelle_population = []

    # Garder le meilleur chromosome (elitisme)
    for chromosome in population:

        valeur = calculer_valeur(chromosome)

        if valeur > meilleure_valeur:
            meilleure_valeur = valeur
            meilleur_chromosome = chromosome.copy()

    nouvelle_population.append(meilleur_chromosome.copy())

    while len(nouvelle_population) < taille_population:

        # Selection par roulette
        parent1 = random.choices(population, weights=fitness, k=1)[0]
        parent2 = random.choices(population, weights=fitness, k=1)[0]

        # Croisement simple
        if random.random() < prob_croisement:

            point = random.randint(1, nb_objets - 1)

            enfant = parent1[:point] + parent2[point:]

            # Verifier la capacite
            if calculer_poids(enfant) > capacite:
                enfant = parent1.copy()

        else:
            enfant = parent1.copy()

        # Mutation
        if random.random() < prob_mutation:

            i = random.randint(0, nb_objets - 1)

            enfant[i] = 1 - enfant[i]

            if calculer_poids(enfant) > capacite:
                enfant[i] = 1 - enfant[i]

        # Ajouter l'enfant
        nouvelle_population.append(enfant)

    population = nouvelle_population

    print("\nGeneration :", generation + 1)
    print("Meilleur chromosome :", meilleur_chromosome)
    print("Valeur :", meilleure_valeur)
    print("Poids :", calculer_poids(meilleur_chromosome))

# =====================================
# 8. Resultat final
# =====================================

print("\n===== RESULTAT FINAL =====")

print("Meilleur chromosome :", meilleur_chromosome)

print("Objets selectionnes :")

for i in range(nb_objets):

    if meilleur_chromosome[i] == 1:
        print("Objet", i + 1)

print("Poids total :", calculer_poids(meilleur_chromosome))
print("Valeur maximale :", meilleure_valeur)
