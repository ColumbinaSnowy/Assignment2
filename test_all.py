"""Compare each solution with a slow brute force on random inputs."""
import random
from itertools import combinations
import nailing_planks, min_max_division, count_distinct_slices
import number_of_disc_intersections, count_triangles


def bf_nails(A, B, C):
    for j in range(1, len(C) + 1):
        if all(any(a <= c <= b for c in C[:j]) for a, b in zip(A, B)):
            return j
    return -1

def bf_minmax(K, A):
    best = [float("inf")]
    def go(i, k, worst):
        if i == len(A):
            best[0] = min(best[0], worst); return
        if k == 0: return
        s = 0
        for e in range(i, len(A)):
            s += A[e]; go(e + 1, k - 1, max(worst, s))
    go(0, K, 0)
    return best[0]

def bf_distinct(A):
    return min(10**9, sum(1 for p in range(len(A)) for q in range(p, len(A))
                          if len(set(A[p:q+1])) == q - p + 1))

def bf_discs(A):
    c = sum(1 for j, k in combinations(range(len(A)), 2) if k - j <= A[j] + A[k])
    return -1 if c > 10**7 else c

def bf_tri(A):
    return sum(1 for x, y, z in combinations(A, 3)
               if x + y > z and y + z > x and x + z > y)

for _ in range(2000):
    M = random.randint(1, 6); N = random.randint(1, 6)
    A = [random.randint(1, 2*M) for _ in range(N)]
    B = [a + random.randint(0, 3) for a in A]; B = [min(b, 2*M) for b in B]
    C = [random.randint(1, 2*M) for _ in range(M)]
    assert nailing_planks.solution(A, B, C) == bf_nails(A, B, C)

    A = [random.randint(0, 5) for _ in range(random.randint(1, 7))]
    K = random.randint(1, 4)
    assert min_max_division.solution(K, 5, A) == bf_minmax(K, A), (K, A)

    A = [random.randint(0, 4) for _ in range(random.randint(1, 10))]
    assert count_distinct_slices.solution(4, A) == bf_distinct(A)

    A = [random.randint(0, 5) for _ in range(random.randint(0, 10))]
    assert number_of_disc_intersections.solution(A) == bf_discs(A)

    A = [random.randint(1, 15) for _ in range(random.randint(0, 9))]
    assert count_triangles.solution(A) == bf_tri(A)

print("All random tests passed.")
