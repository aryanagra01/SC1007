# Question: Find Pair With Absolute Difference K
#
# Given a sorted array A of distinct integers and an integer K,
# find two DIFFERENT indices i and j such that:
#
# abs(A[i] - A[j]) == K
#
# Requirements:
# - The array is sorted in ascending order.
# - All elements are distinct.
# - K >= 0.
# - You must use two different indices (i < j).
# - Return [i, j] if a valid pair exists.
# - Return [-1, -1] if no valid pair exists.
# - Required time complexity: O(n).
#
# Example 1:
# A = [1, 3, 6, 10], K = 3
# Output: [1, 2]
# Because abs(3 - 6) = 3
#
# Example 2:
# A = [1, 3, 6, 10], K = 4
# Output: [2, 3]
# Because abs(6 - 10) = 4
#
# Example 3:
# A = [1, 3, 6, 10], K = 20
# Output: [-1, -1]
#
# Example 4:
# A = [1, 3, 6, 10], K = 0
# Output: [-1, -1]
# Since all elements are distinct, no two different
# indices can have an absolute difference of 0.


def pair_with_difference(A, K):
    # Write your solution here.
    left, right = 0, 1
    