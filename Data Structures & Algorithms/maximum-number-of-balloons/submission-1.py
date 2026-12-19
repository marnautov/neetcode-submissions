class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        available = Counter(text)
        required = Counter('balloon')

        return min(
            available[char] // freq
            for char, freq in required.items()
        )