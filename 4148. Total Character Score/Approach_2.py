class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        return sum(min(word.count(c),l) for c , l in zip(chars, limits))