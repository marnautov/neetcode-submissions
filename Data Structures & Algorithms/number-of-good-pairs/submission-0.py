class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        """
        Time: O(n^2)
        Space: O(1)
        n - number of elements
        """
        count = 0

        for i in range(len(nums) - 1):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    count += 1

        return count