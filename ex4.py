import random


def aco_sac_a_dos(V, p, C, m=None, alpha=1.0, beta=2.0, rho=0.1, Q=1.0,
                  itermax=100, tau0=1.0):
    n = len(V)
    if m is None:
        m = n
    tau = [[tau0] * n for _ in range(n)]
    eta = [[V[j] / p[j] for j in range(n)] for _ in range(n)]
    meilleure_solution = [0] * n
    meilleure_valeur = 0

    for _ in range(itermax):
        solutions = []
        for _k in range(m):
            x = [0] * n
            restant = C
            courant = random.randrange(n)
            ordre_selection = []
            if p[courant] <= restant:
                x[courant] = 1
                restant -= p[courant]
                ordre_selection.append(courant)
            while True:
                candidats = [j for j in range(n) if x[j] == 0 and p[j] <= restant]
                if not candidats:
                    break
                poids = [(tau[courant][j] ** alpha) * (eta[courant][j] ** beta)
                         for j in candidats]
                suivant = random.choices(candidats, weights=poids, k=1)[0]
                x[suivant] = 1
                restant -= p[suivant]
                ordre_selection.append(suivant)
                courant = suivant
            z = sum(V[i] * x[i] for i in range(n))
            solutions.append((x, z, ordre_selection))
            if z > meilleure_valeur:
                meilleure_valeur = z
                meilleure_solution = list(x)

        for i in range(n):
            for j in range(n):
                tau[i][j] *= (1 - rho)

        for x, z, ordre_selection in solutions:
            for a, b in zip(ordre_selection, ordre_selection[1:]):
                tau[a][b] += Q * z / C

    return meilleure_solution, meilleure_valeur


if __name__ == "__main__":
    random.seed(1)
    V = [60, 100, 120, 80, 30, 50]
    p = [10, 20, 30, 15, 5, 12]
    C = 50
    solution, valeur = aco_sac_a_dos(V, p, C)
    print(solution, valeur, sum(pi * xi for pi, xi in zip(p, solution)))
