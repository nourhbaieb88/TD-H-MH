
# ==========================================
# RECHERCHE TABOUE POUR LE PROBLEME TSP 
# ==========================================

# 1. Matrice des distances entre les villes
distances = [
    [0,  2,  9, 10,  7],
    [2,  0,  6,  4,  3],
    [9,  6,  0,  8,  5],
    [10, 4,  8,  0,  6],
    [7,  3,  5,  6,  0]
]

# Noms des villes
villes = ["A", "B", "C", "D", "E"]

# 2. Parametres de l'algorithme
nb_iterations = 10
taille_taboue = 5


# 3. Fonction pour calculer le cout d'une solution
def calculer_cout(solution):

    cout = 0

    for i in range(len(solution) - 1):
        cout += distances[solution[i]][solution[i + 1]]

    # Retour a la ville de depart
    cout += distances[solution[-1]][solution[0]]

    return cout


# 4. Fonction pour afficher une solution
def afficher_solution(solution):

    resultat = []

    for ville in solution:
        resultat.append(villes[ville])

    resultat.append(villes[solution[0]])

    return " -> ".join(resultat)


# 5. Solution initiale
solution = [0, 1, 2, 3, 4]

meilleure_solution = solution.copy()
meilleur_cout = calculer_cout(solution)

# Liste taboue vide au debut
liste_taboue = []


# 6. Algorithme de recherche taboue
for iteration in range(nb_iterations):

    meilleur_voisin = None
    meilleur_cout_voisin = float("inf") # inf = infinie
    meilleur_mouvement = None

    # Generer tous les voisins avec SWAP
    for i in range(1, len(solution)):
        for j in range(i + 1, len(solution)):

            voisin = solution.copy()

            # Echanger deux villes
            voisin[i], voisin[j] = voisin[j], voisin[i]

            cout = calculer_cout(voisin)

            # Memoriser le mouvement
            mouvement = tuple(sorted((solution[i], solution[j])))

            # Verifier si le mouvement est tabou
            est_tabou = mouvement in liste_taboue
            # Garder le meilleur voisin autorise
            if not est_tabou and cout < meilleur_cout_voisin:

                meilleur_voisin = voisin
                meilleur_cout_voisin = cout
                meilleur_mouvement = mouvement

    # Accepter le meilleur voisin
    solution = meilleur_voisin.copy()

    # Ajouter le mouvement dans la liste taboue
    if len(liste_taboue) >= taille_taboue:
        liste_taboue.pop(0)

    liste_taboue.append(meilleur_mouvement)

    # Mettre a jour la meilleure solution globale
    if meilleur_cout_voisin < meilleur_cout:

        meilleure_solution = solution.copy()
        meilleur_cout = meilleur_cout_voisin

    # Affichage des resultats
    print("\nIteration :", iteration + 1)

    print("Solution actuelle :", afficher_solution(solution))

    print("Cout actuel :", meilleur_cout_voisin)

    print("Mouvement effectue :",
          villes[meilleur_mouvement[0]],
          "-",
          villes[meilleur_mouvement[1]])

    print("Liste taboue :")

    for mouvement in liste_taboue:
        print(villes[mouvement[0]], "-", villes[mouvement[1]])


# 7. Resultat final
print("\n========== RESULTAT FINAL ==========")

print("Meilleure solution :", afficher_solution(meilleure_solution))

print("Meilleur cout :", meilleur_cout)
