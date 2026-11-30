"""
Codility Lesson 6 - NumberOfDiscIntersections
Disc i covers [i - A[i], i + A[i]] on the x-axis. Count intersecting pairs.
Return -1 if the count exceeds 10,000,000.

Approach: sort + scan.
Sort the start points and end points separately. Walk through the end
points in order; before each one, add every disc that starts at or before
it to the 'active' count. The disc that ends here overlaps every other
active disc, so add (active - 1), then remove it (active -= 1).
Time: O(N log N)   Space: O(N)
"""

LIMIT = 10_000_000


def solution(A):
    n = len(A)
    if n < 2:
        return 0
    starts = sorted(i - A[i] for i in range(n))
    ends = sorted(i + A[i] for i in range(n))

    count = 0
    active = 0                                # discs open at the current end point
    j = 0                                     # pointer into starts
    for i in range(n):
        # open every disc that starts at or before this end point
        while j < n and starts[j] <= ends[i]:
            active += 1
            j += 1
        count += active - 1                   # closing disc meets all other open discs
        active -= 1                           # close it
        if count > LIMIT:
            return -1
    return count


if __name__ == "__main__":
    print(solution([1, 5, 2, 1, 4, 0]))  # 11
