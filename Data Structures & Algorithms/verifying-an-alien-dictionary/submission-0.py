class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        """
        Time: O(n * m * log n)
        Space: O(n * m)
        n - number of words
        m - maximum word length
        """
        rank = {char : i for i, char in enumerate(order)}

        encoded = [
            [rank[char] for char in word]
            for word in words
        ]

        return encoded == sorted(encoded)