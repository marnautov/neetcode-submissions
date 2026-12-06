class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        moved = True
        end = len(nums) - 1
        while moved:
            moved = False

            for i in range(end):
                if nums[i + 1] < nums[i]:
                    nums[i + 1], nums[i] = nums[i], nums[i + 1]
                    moved = True
            
            end -= 1