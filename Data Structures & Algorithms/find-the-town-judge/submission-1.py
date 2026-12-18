class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        score = [0] * n

        for a, b in trust:
            score[a - 1] -= 1
            score[b - 1] += 1

        for person, value in enumerate(score, start=1):
            if value == n - 1:
                return person

        return -1