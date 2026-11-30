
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
# 3. Calculer le poids total
# =====================================

def calculer_poids(chromosome):

    total = 0

    for i in range(nb_objets):
        total += chromosome[i] * poids[i]

    return total


# =====================================
# 4. Calculer la valeur totale
# =====================================

def calculer_valeur(chromosome):

    total = 0

    for i in range(nb_objets):
        total += chromosome[i] * valeurs[i]

    return total


# =====================================
# 5. Creer la population initiale
# =====================================

population = []

while len(population) < taille_population:

    chromosome = []

    for j in range(nb_objets):
        chromosome.append(random.randint(0, 1))

    if calculer_poids(chromosome) <= capacite:
        population.append(chromosome)


# =====================================
# 6. Calculer la fitness
# =====================================

def calculer_fitness(chromosome):

    return calculer_valeur(chromosome)


# =====================================
# 7. Selection par roulette
# =====================================

def selection_roulette(population):

    fitness = []

    for chromosome in population:
        fitness.append(calculer_fitness(chromosome))

    if sum(fitness) == 0:
        parent = random.choice(population)

    else:
        parent = random.choices(
            population,
            weights=fitness,
            k=1
        )[0]

    return parent.copy()


# =====================================
# 8. Croisement simple a un point
# =====================================

def croisement(parent1, parent2):

    point = random.randint(1, nb_objets - 1)

    enfant = parent1[:point] + parent2[point:]

    if calculer_poids(enfant) <= capacite:
        return enfant

    else:
        return parent1.copy()


# =====================================
# 9. Mutation
# =====================================

def mutation(chromosome):

    if random.random() < prob_mutation:

        i = random.randint(0, nb_objets - 1)

        nouveau = chromosome.copy()

        nouveau[i] = 1 - nouveau[i]

        if calculer_poids(nouveau) <= capacite:
            chromosome = nouveau

    return chromosome


# =====================================
# 10. Algorithme genetique
# =====================================

meilleure_solution = None
meilleure_valeur = -1

for generation in range(nb_generations):

    # Chercher le meilleur individu
    for chromosome in population:

        valeur = calculer_valeur(chromosome)

        if valeur > meilleure_valeur:

            meilleure_valeur = valeur
            meilleure_solution = chromosome.copy()

    # Creer une nouvelle population
    nouvelle_population = []

    # Elitisme : garder le meilleur individu
    nouvelle_population.append(meilleure_solution.copy())

    while len(nouvelle_population) < taille_population:

        # Selectionner deux parents
        parent1 = selection_roulette(population)
        parent2 = selection_roulette(population)

        # Croisement selon sa probabilite
        if random.random() < prob_croisement:

            enfant = croisement(parent1, parent2)

        else:

            enfant = parent1.copy()

        # Mutation
        enfant = mutation(enfant)

        # Ajouter l'enfant
        nouvelle_population.append(enfant)

    # Remplacer l'ancienne population
    population = nouvelle_population

    print("Generation", generation + 1)
    print("Meilleure solution :", meilleure_solution)
    print("Valeur :", meilleure_valeur)
    print("Poids :", calculer_poids(meilleure_solution))
    print("------------------------")


# =====================================
# 11. Resultat final
# =====================================

print("\n===== RESULTAT FINAL =====")

print("Meilleure solution :", meilleure_solution)

print("Objets selectionnes :")

for i in range(nb_objets):

    if meilleure_solution[i] == 1:
        print("Objet", i + 1)

print("Poids total :", calculer_poids(meilleure_solution))
print("Valeur maximale :", meilleure_valeur)
