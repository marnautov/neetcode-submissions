class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        """
        Time: O(n * m)
        Space: O(1)
        n - number of words
        m - maximum word length
        """
        rank = {char: idx for idx, char in enumerate(order)}

        for i in range(1, len(words)):
            word1, word2 = words[i - 1], words[i]

            max_len = max(len(word1), len(word2))

            for j in range(max_len):
                rank1 = rank[word1[j]] if j < len(word1) else -1
                rank2 = rank[word2[j]] if j < len(word2) else -1

                if rank2 > rank1:
                    break

                if rank2 < rank1:
                    return False

        return True