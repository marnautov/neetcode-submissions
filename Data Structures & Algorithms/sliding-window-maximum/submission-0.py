class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        q = deque()

        i, j = 0, 0
        while j < k:
            while q and nums[j] >= nums[q[-1]]:
                q.pop()

            q.append(j)
            j += 1

        result.append(nums[q[0]])


        while j < len(nums):
            while q and nums[j] >= nums[q[-1]]:
                q.pop()
            
            q.append(j)

            i += 1
            j += 1

            while q and q[0] < i:
                q.popleft()

            result.append(nums[q[0]])

        return result