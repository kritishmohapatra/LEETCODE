class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        arr=sorted(Counter(s).values())
        n=len(arr)
        return sum(arr[:n-k]) if n>k else 0

        