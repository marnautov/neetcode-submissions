class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        missing = set(range(1, len(nums) + 1))

        for num in nums:
            missing.discard(num)

        return list(missing)