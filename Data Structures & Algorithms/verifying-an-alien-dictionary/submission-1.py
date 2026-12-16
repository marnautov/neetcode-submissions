class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        """
        Time: O(n * m)
        Space: O(n * m)
        n - number of words
        m - maximum word length
        """
        rank = {char : i for i, char in enumerate(order)}

        encoded = [
            [rank[char] for char in word]
            for word in words
        ]

        return all(
            encoded[i - 1] <= encoded[i]
            for i in range(1, len(encoded))
        )