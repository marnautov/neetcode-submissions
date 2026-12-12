class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Recursive block swap approach.
        Time: O(n)
        Space: O(n) in the worst case due to the recursion stack.
        """
        def rotate_segment(left: int, right: int, k: int) -> None:
            n = right - left + 1
            k %= n

            if k == 0:
                return

            j = right - k + 1

            while j <= right:
                nums[left], nums[j] = nums[j], nums[left]
                left += 1
                j += 1

            rotate_segment(left, right, k)

        rotate_segment(0, len(nums) - 1, k)
        