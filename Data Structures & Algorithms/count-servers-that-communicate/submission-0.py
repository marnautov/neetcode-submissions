class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        row_count = [0] * len(grid)
        col_count = [0] * len(grid[0])

        for r, row in enumerate(grid):
            for c, value in enumerate(row):
                if value == 1:
                    row_count[r] += 1
                    col_count[c] += 1

        count = 0
        for r, row in enumerate(grid):
            for c, value in enumerate(row):
                if value == 1:
                    if row_count[r] >= 2 or col_count[c] >= 2:
                        count += 1

        return count