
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

nb_iterations = 10
taille_taboue = 5

# =====================================
# 3. Calculer le poids total
# =====================================

def calculer_poids(solution):

    total = 0

    for i in range(nb_objets):
        total += solution[i] * poids[i]

    return total


# =====================================
# 4. Calculer la valeur totale
# =====================================

def calculer_valeur(solution):

    total = 0

    for i in range(nb_objets):
        total += solution[i] * valeurs[i]

    return total


# =====================================
# 5. Recherche taboue
# =====================================

solution = [0, 0, 0, 0, 0]

meilleure_solution = solution.copy()
meilleure_valeur = calculer_valeur(solution)

liste_taboue = []

for iteration in range(nb_iterations):

    meilleur_voisin = None
    meilleure_valeur_voisin = -1
    meilleure_mouvement = None

    # Generer les voisins
    for i in range(nb_objets):

        voisin = solution.copy()

        # Inverser un bit
        voisin[i] = 1 - voisin[i]

        # Verifier la capacite
        if calculer_poids(voisin) <= capacite:

            valeur = calculer_valeur(voisin)

            # Garder le meilleur voisin non tabou
            if (i not in liste_taboue) and valeur > meilleure_valeur_voisin:

                meilleur_voisin = voisin.copy()
                meilleure_valeur_voisin = valeur
                meilleure_mouvement = i

    # Arreter si aucun voisin acceptable
    if meilleur_voisin is None:
        break

    # Accepter le meilleur voisin
    solution = meilleur_voisin.copy()

    # Mettre a jour la liste taboue
    if len(liste_taboue) >= taille_taboue:
        liste_taboue.pop(0)

    liste_taboue.append(meilleure_mouvement)

    # Mettre a jour la meilleure solution
    if meilleure_valeur_voisin > meilleure_valeur:

        meilleure_valeur = meilleure_valeur_voisin
        meilleure_solution = solution.copy()

    print("Iteration", iteration + 1)
    print("Solution :", solution)
    print("Poids :", calculer_poids(solution))
    print("Valeur :", calculer_valeur(solution))
    print("Liste taboue :", liste_taboue)
    print("------------------------")


# =====================================
# 6. Resultat final
# =====================================

print("\n===== RESULTAT FINAL =====")

print("Meilleure solution :", meilleure_solution)
print("Poids total :", calculer_poids(meilleure_solution))
print("Valeur maximale :", meilleure_valeur)
