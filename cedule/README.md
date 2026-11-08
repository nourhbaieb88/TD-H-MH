# Ordonnancement des maintenances par algorithme génétique

Ce dossier contient une résolution par algorithme génétique du problème
d'ordonnancement des maintenances des unités de production. Le programme à
exécuter est `main.py`.

## 1. Données du problème

On considère 7 unités de production et 4 intervalles de temps.

| Unité | Capacité (MW) | Motifs de maintenance possibles |
|---|---:|---|
| 1 | 20 | `1100`, `0110`, `0011` |
| 2 | 15 | `1100`, `0110`, `0011` |
| 3 | 35 | `1000`, `0100`, `0010`, `0001` |
| 4 | 40 | `1000`, `0100`, `0010`, `0001` |
| 5 | 15 | `1000`, `0100`, `0010`, `0001` |
| 6 | 15 | `1000`, `0100`, `0010`, `0001` |
| 7 | 10 | `1000`, `0100`, `0010`, `0001` |

La demande des quatre intervalles est respectivement de 80, 90, 65 et 70 MW.
La capacité totale installée est de 150 MW. Dans un motif, `1` indique que
l'unité est en maintenance pendant l'intervalle correspondant, et `0` qu'elle
est disponible.

## 2. Formulation du problème

Soit \(x_{it}\) égal à 1 si l'unité \(i\) est en maintenance à l'intervalle
\(t\), et à 0 sinon. La réserve disponible à l'intervalle \(t\) est :

\[
R_t = 150 - D_t - \sum_{i=1}^{7} C_i x_{it}
\]

où \(D_t\) est la demande et \(C_i\) la capacité de l'unité \(i\).

L'objectif est de maximiser la plus petite réserve sur les quatre intervalles,
afin d'éviter qu'un intervalle soit beaucoup moins bien couvert que les autres :

\[
\max z,\qquad z \le R_t \quad (t=1,\ldots,4),\qquad z \ge 0.
\]

Chaque unité doit utiliser l'un des motifs de maintenance autorisés dans le
tableau. Une cédule est réalisable si toutes ses réserves sont positives ou
nulles. Dans le programme, une cédule ayant une réserve négative reçoit une
fitness de 0 ; sinon sa fitness est sa réserve minimale.

## 3. Représentation d'une solution

Un chromosome est une liste de sept motifs, un par unité. Par exemple,
`["1100", "0110", "1000", ...]` décrit les maintenances des unités 1, 2, 3,
etc. Chaque motif est choisi dans la liste autorisée pour son unité.

## 4. Étapes de l'algorithme génétique

1. **Initialisation** : créer aléatoirement une population de 50 chromosomes
   valides, en choisissant pour chaque unité un de ses motifs autorisés.
2. **Évaluation** : calculer les quatre réserves de chaque chromosome, puis sa
   fitness (réserve minimale si elle est non négative, sinon 0).
3. **Sélection par loterie (roulette)** : choisir les parents avec une
   probabilité proportionnelle à leur fitness. Si toutes les fitness valent 0,
   tirer un parent uniformément au hasard.
4. **Croisement** : avec une probabilité de 0,8, choisir un point de coupure
   entre deux unités et échanger les parties des chromosomes après ce point.
   Sinon, les parents sont copiés sans croisement.
5. **Mutation par inversion** : avec une probabilité de 0,3 pour chaque enfant,
   choisir deux positions et inverser l'ordre des motifs entre ces positions.
   L'inversion est faite soit parmi les unités 1–2, soit parmi les unités
   3–7. Les unités d'un même groupe ont les mêmes motifs autorisés, ce qui
   conserve la validité des chromosomes. Le programme peut aussi être adapté
   pour tester d'autres mutations.
6. **Remplacement et élitisme** : former la génération suivante à partir des
   enfants et y conserver le meilleur chromosome trouvé, afin de ne pas perdre
   la meilleure solution.
7. **Arrêt et résultat** : répéter l'évaluation et la reproduction pendant
   100 générations, puis afficher la meilleure cédule, ses réserves par
   intervalle et sa performance (fitness) en MW.

Le générateur aléatoire est initialisé avec `random.seed(42)` dans le
programme ; les résultats sont donc reproductibles avec les mêmes paramètres.