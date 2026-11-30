"""
Problem: Two Sum
Difficulty: Easy
Source: https://leetcode.com/problems/two-sum/description/

Approach:
Use a two nested for-loops to test the sum of all unique
combinations of integers. Once you find the combination
that sums to target, return the indices.
"""




class Solution:

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        nums_size = len(nums)

        if not (2 <= len(nums) <= 10**4):
            raise ValueError("List size must be 2 <= list-size <= 10^4.")
        if not all(-10**9 <= integer <= 10**9 for integer in nums):
            raise ValueError("All integers must be -10**9 <= integer <= 10**9")
        if not (-10**9 <= target <= 10**9):
            raise ValueError("Target interger must be -10**9 <= integer <= 10**9")

        
        for i in range(nums_size):
            for j in range(i + 1, nums_size):
                if nums[i] + nums[j] == target:
                    return [i, j]


solution = Solution()

assert solution.twoSum([2, 7, 11, 15], 9) == [0, 1]
assert solution.twoSum([3, 2, 4], 6) == [1, 2]
assert solution.twoSum([3, 3], 6) == [0, 1]
assert solution.twoSum([11, 15, 2, 3, -2, 9], 7) == [4, 5]