from collections import defaultdict, deque

class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        pos_s = defaultdict(deque)
        for i, ch in enumerate(s):
            pos_s[ch].append(i)

        total = 0
        for j, ch in enumerate(t):
            i = pos_s[ch].popleft()
            total += abs(i - j)

        return total