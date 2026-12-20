class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        """
        Time: O(m * n)
        Space: O(m * n)
        m - number of rows
        n - number of columns
        """
        ROWS, COLS = len(image), len(image[0])
        original_color = image[sr][sc]

        if original_color == color:
            return image

        def dfs(r: int, c: int) -> None:
            if not (0 <= r < ROWS and 0 <= c < COLS):
                return

            if original_color != image[r][c]:
                return

            image[r][c] = color

            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        dfs(sr, sc)

        return image