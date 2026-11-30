"""
Codility Lesson 15 - CountDistinctSlices
Count slices (P, Q) in which no value repeats. Cap the result at 1,000,000,000.

Approach: sliding window (caterpillar).
For each back index, push front forward while A[front] is not yet in the
window. Every slice starting at back and ending before front is distinct,
so add (front - back). Then remove A[back] before moving back forward.
Time: O(N)   Space: O(M)
"""

LIMIT = 1_000_000_000


def solution(M, A):
    n = len(A)
    count = 0
    front = 0
    seen = [False] * (M + 1)                  # seen[v] is True if v is in the window
    for back in range(n):
        # extend the window while the next value is new
        while front < n and not seen[A[front]]:
            seen[A[front]] = True
            front += 1
        count += front - back                 # slices back..back, ..., back..front-1
        if count >= LIMIT:                    # task says: cap at 1,000,000,000
            return LIMIT
        seen[A[back]] = False                 # drop A[back] from the window
    return count


if __name__ == "__main__":
    print(solution(6, [3, 4, 5, 5, 2]))  # 9
