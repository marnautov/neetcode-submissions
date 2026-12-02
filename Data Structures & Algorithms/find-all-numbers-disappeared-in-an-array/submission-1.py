class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        """
        In-place negative marking.
        Time: O(n)
        Auxiliary space: O(1)
        """
        for num in nums:
            if nums[abs(num) - 1] > 0:
                nums[abs(num) - 1] *= -1

        return [i + 1 for i, n in enumerate(nums) if n > 0]