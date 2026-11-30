import random

W = 0.8
C2 = 2.0
C3 = 2.0
XMIN = -5.0
XMAX = 5.0
VMAX = 2.0


def f(x):
    return -x * x + 4 * x


def iteration_exemple(x, v, r1=0.5, r2=0.5):
    pbest = list(x)
    gbest = max(pbest, key=f)
    print("pbest =", pbest, "gbest =", gbest)
    v1 = [W * vi + C2 * r1 * (pb - xi) + C3 * r2 * (gbest - xi)
          for xi, vi, pb in zip(x, v, pbest)]
    x1 = [xi + vi for xi, vi in zip(x, v1)]
    pbest1 = [x1[i] if f(x1[i]) > f(pbest[i]) else pbest[i] for i in range(len(x))]
    gbest1 = max(pbest1, key=f)
    print("v1 =", v1)
    print("x1 =", x1)
    print("pbest1 =", pbest1, "gbest1 =", gbest1)


def initialiser_essaim(n):
    x = [random.uniform(XMIN, XMAX) for _ in range(n)]
    v = [random.uniform(-VMAX, VMAX) for _ in range(n)]
    pbest = list(x)
    fpbest = [f(xi) for xi in x]
    i_best = max(range(n), key=lambda i: fpbest[i])
    gbest = pbest[i_best]
    fgbest = fpbest[i_best]
    return x, v, pbest, fpbest, gbest, fgbest


def pso(n=20, itermax=100):
    x, v, pbest, fpbest, gbest, fgbest = initialiser_essaim(n)
    for _ in range(itermax):
        for i in range(n):
            r1 = random.random()
            r2 = random.random()
            v[i] = W * v[i] + C2 * r1 * (pbest[i] - x[i]) + C3 * r2 * (gbest - x[i])
            v[i] = max(-VMAX, min(VMAX, v[i]))
            x[i] = max(XMIN, min(XMAX, x[i] + v[i]))
            fx = f(x[i])
            if fx > fpbest[i]:
                fpbest[i] = fx
                pbest[i] = x[i]
            if fpbest[i] > fgbest:
                fgbest = fpbest[i]
                gbest = pbest[i]
    return gbest, fgbest


if __name__ == "__main__":
    iteration_exemple([2, 4, -1], [0, 0, 0])
    print(pso())
