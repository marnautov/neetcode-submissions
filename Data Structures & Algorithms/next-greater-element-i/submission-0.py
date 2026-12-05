class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        items: dict[int, int] = {}

        stack = []
        for i in range(len(nums2)):
            while stack and nums2[i] > nums2[stack[-1]]:
                idx = stack.pop()
                items[nums2[idx]] = nums2[i]

            stack.append(i)

        return [items.get(n, -1) for n in nums1]