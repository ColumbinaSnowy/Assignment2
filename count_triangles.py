"""
Codility Lesson 15 - CountTriangles
Count triplets P < Q < R whose values can form a triangle.

Approach: sort + two pointers.
After sorting, for x <= y <= z only x + y > z needs checking.
Fix the largest side at index k. With left = 0 and right = k - 1:
if A[left] + A[right] > A[k], every index from left to right-1 also works
with right, so add (right - left) and move right down; otherwise move left up.
Time: O(N^2)   Space: O(1) besides sorting
"""


def solution(A):
    A = sorted(A)                             # sorting doesn't change the set of triplets
    n = len(A)
    count = 0
    for k in range(n - 1, 1, -1):             # k = n-1 down to 2
        left, right = 0, k - 1
        while left < right:
            if A[left] + A[right] > A[k]:
                count += right - left         # all pairs (left..right-1, right) work
                right -= 1
            else:
                left += 1                     # sum too small: need a bigger short side
    return count


if __name__ == "__main__":
    print(solution([10, 2, 5, 1, 8, 12]))  # 4
