class Solution(object):
    def countValidStrings(self, n, k):
        MOD = 10**9 + 7

        if k >= n:
            return pow(26, n, MOD)

        return (pow(26, k, MOD) * pow(25, n-k, MOD)) % MOD