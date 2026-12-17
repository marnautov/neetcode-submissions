class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        degrees = { person: [0, 0] for person in range(1, n + 1)}

        for a, b in trust:
            degrees[a][1] += 1
            degrees[b][0] += 1

        for person, (in_degree, out_degree) in degrees.items():
            if out_degree == 0 and in_degree == n - 1:
                return person

        return -1