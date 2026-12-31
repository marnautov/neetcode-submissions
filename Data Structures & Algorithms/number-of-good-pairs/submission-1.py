class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        freq = Counter(nums)

        return sum(
            c * (c - 1) // 2
            for c in freq.values()
        )