"""
Codility Lesson 14 - NailingPlanks
Find the fewest nails (taken in order from index 0) that nail every plank.

Approach: binary search on the number of nails.
For a guess num_nails, sort the first num_nails nail positions. For each
plank, binary-search for the first nail >= the plank's start; the plank is
nailed only if that nail exists and is <= the plank's end.
Time: O((N + M) * log M * log M)   Space: O(M)
"""
from bisect import bisect_left


def can_nail_all(A, B, C, num_nails):
    """Return True if the first num_nails nails nail every plank."""
    sorted_nails = sorted(C[:num_nails])      # first num_nails nails, sorted
    for i in range(len(A)):
        start_plank, end_plank = A[i], B[i]
        # find the first nail >= start_plank (lower bound)
        index = bisect_left(sorted_nails, start_plank)
        # no such nail, or it lies past the end of the plank
        if index == len(sorted_nails) or sorted_nails[index] > end_plank:
            return False
    return True


def solution(A, B, C):
    M = len(C)                                # C holds the nail positions
    min_nails, max_nails = 1, M
    result = -1
    while min_nails <= max_nails:
        mid_nails = (min_nails + max_nails) // 2
        if can_nail_all(A, B, C, mid_nails):
            result = mid_nails
            max_nails = mid_nails - 1         # try fewer nails
        else:
            min_nails = mid_nails + 1         # need more nails
    return result


if __name__ == "__main__":
    print(solution([1, 4, 5, 8], [4, 5, 9, 10], [4, 6, 7, 10, 2]))  # 4
