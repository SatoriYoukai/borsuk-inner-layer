"""Integer checks for A ten-point test for the strict inner layer.

Run python -IBS verify.py with Python 3.10 or later. Coordinates here are
multiples of 1/D. The contraction in the supplement defines the exact points.
No floating-point arithmetic, data files or optimization packages are used.
"""
from itertools import combinations, permutations, product
from math import prod

D = 10**8
S = D**2
X = [
    (41573468,  23897167,  52962732,  -2409227),
    (17432507, -39654816,  -6758489,  40155255),
    (24743343,  34993583, -44256828, -14324492),
    (51527391, -17265162,  31538220, -42727821),
    (77818716,         0, -35870755,  12551349),
    ( 1104715, -40846914,  -6614286, -27330359),
    ( 4911594,  48069024,  12833024,  13916043),
    (83430878,         0,    760789, -23210122),
    (       0, -50000000,         0,         0),
    (       0,  50000000,         0,         0),
]
O = (32900000, -100000, 0, 0)
M = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3),
     (0, 4), (0, 5), (4, 5), (4, 6), (5, 6), (3, 6)]
INNER = M + [(1, 7), (6, 7)]
P, Q = [0, 2, 4, 6, 7], [1, 3, 4, 7]
E = INNER + [(i, 8) for i in P] + [(i, 9) for i in Q]
C = [0, 5, 4, 6, 3, 2, 1]
LABELS = [3, 0, 2, 3, 1, 2, 0, 2]


def require(condition, *details):
    if not condition:
        raise ValueError(details)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def minus(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


def sq(u):
    return dot(u, u)


def distances():
    require(len(X) == 10 and all(len(x) == 4 for x in X), "shape")
    require(len(E) == len(set(E)) == 22 and
            all(0 <= i < j < 10 and i < 8 for i, j in E), "edges")
    residual = 0
    for i, j in combinations(range(10), 2):
        d = sq(minus(X[i], X[j]))
        require(100 * d > 3 * S, "separation", i, j)
        if (i, j) in E:
            residual = max(residual, abs(d - S))
        elif (i, j) == (8, 9):
            require(d == S, "fixed chord")
        else:
            require(100 * d < 91 * S, "nonedge", i, j)
    require(residual == 159961662 and residual * 10**8 < 2 * S, "residual")
    require(sq(minus(X[8], O)) * 10**6 == 357242 * S, "p")
    require(sq(minus(X[9], O)) * 10**6 == 359242 * S, "q")
    for i, x in enumerate(X[:8]):
        require(x[0] * 1000 > 11 * D, "first coordinate", i)
        require(sq(minus(x, O)) * 1000 < 347 * S, "inner radius", i)
    rows = [minus(x, X[8]) for x in X[:4]]
    det = 0
    for perm in permutations(range(4)):
        inv = sum(perm[i] > perm[j] for i, j in combinations(range(4), 2))
        det += (-1)**inv * prod(rows[i][perm[i]] for i in range(4))
    require(100 * abs(det) > 15 * D**4, "affine span")
    return residual


def jacobian():
    # H = D J. Only points 0 through 7 move.
    H = [[2 * ((i == k) - (j == k)) * (X[i][a] - X[j][a])
          for k in range(8) for a in range(4)] for i, j in E]
    require(S % 25 == 0, "shift")
    G = [[dot(u, v) - (S // 25 if i == j else 0)
          for j, v in enumerate(H)] for i, u in enumerate(H)]
    prev = 1
    n = len(G)
    for k in range(n):
        pivot = G[k][k]
        require(pivot > 0, "nonpositive pivot", k)
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value, rem = divmod(pivot * G[i][j] - G[i][k] * G[k][j], prev)
                require(rem == 0, "inexact division", k, i, j)
                G[i][j] = value
        prev = pivot
    return n


def projections():
    W = [x[2:] for x in X[:8]]
    signs = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    for i, (x, y) in enumerate(W):
        a, b = signs[LABELS[i]]
        require(10 * a * (4 * x + y) > D and 10 * b * (4 * y - x) > D,
                "quadrant", i)
        require(18**2 * S < 10**4 * sq(W[i]) < 60**2 * S, "length", i)
    for i, j in INNER:
        require(100 * dot(W[i], W[j]) < -S, "angle", i, j)
    require(sorted(C) == list(range(7)), "cycle vertices")
    for i, j in zip(C, C[1:] + C[:1]):
        require(tuple(sorted((i, j))) in M, "cycle edge", i, j)
        det = W[i][0] * W[j][1] - W[i][1] * W[j][0]
        require(100 * (-4 * det + 7 * dot(W[i], W[j])) > 4 * S,
                "deviation", i, j)


def proper(labels, edges):
    return all(labels[i] != labels[j] for i, j in edges)


def colors():
    require(proper(LABELS, INNER), "quadrant coloring")
    for neighbors, witnesses in [(P, [6, 4, 2, 0]), (Q, [1, 4, 7, 3])]:
        require(all(v in neighbors and LABELS[v] == c
                    for c, v in enumerate(witnesses)), "witnesses", witnesses)
    f = LABELS.copy()
    f[1] = 1
    require(proper(f, INNER), "first change")
    f[0] = 0
    f += [3, 0]
    require(proper(f, E + [(8, 9)]), "full coloring")
    require(not any(proper(g, M) for g in product(range(3), repeat=7)),
            "three colors")
    for e in M:
        subgraph = [edge for edge in M if edge != e]
        require(any(proper(g, subgraph) for g in product(range(3), repeat=7)),
                "criticality", e)
    return f


if __name__ == "__main__":
    maximum = distances()
    pivots = jacobian()
    projections()
    coloring = colors()
    print("OK | max abs residual =", maximum, "/", S,
          "| positive pivots =", pivots, "| colors =", coloring)
