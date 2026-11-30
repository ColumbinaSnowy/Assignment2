"""
Codility Lesson 14 - MinMaxDivision
Split A into at most K consecutive blocks so the largest block sum is minimal.

Approach: binary search on the answer (the largest block sum).
The answer lies between max(A) and sum(A). For a candidate mid_sum, greedily
fill blocks without exceeding it and count the blocks needed. If that count
is <= K, mid_sum is achievable (empty blocks make up the rest).
Time: O(N * log(sum(A)))   Space: O(1)
"""


def solution(K, M, A):
    # K = max number of blocks, M = max value in A, A = the array
    min_sum = max(A)                          # a block must hold the largest element
    max_sum = sum(A)                          # one block holding everything
    result = max_sum
    while min_sum <= max_sum:
        mid_sum = (min_sum + max_sum) // 2

        # greedy: count blocks needed so no block sum exceeds mid_sum
        blocks_needed = 1
        current_block_sum = 0
        for val in A:
            if current_block_sum + val > mid_sum:
                blocks_needed += 1            # val doesn't fit: start a new block
                current_block_sum = val
            else:
                current_block_sum += val

        if blocks_needed <= K:
            result = mid_sum                  # feasible: try a smaller limit
            max_sum = mid_sum - 1
        else:
            min_sum = mid_sum + 1             # too small: raise the limit
    return result


if __name__ == "__main__":
    print(solution(3, 5, [2, 1, 5, 1, 2, 2, 2]))  # 6
