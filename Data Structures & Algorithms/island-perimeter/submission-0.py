class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        def is_border(r: int, c: int) -> bool:
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return True

            return not grid[r][c]
            
        p = 0
        for r, row in enumerate(grid):
            for c, val in enumerate(row):
                if val == 1:
                    p += sum([
                        is_border(r - 1, c),
                        is_border(r + 1, c),
                        is_border(r, c + 1),
                        is_border(r, c - 1)
                    ])

        return p