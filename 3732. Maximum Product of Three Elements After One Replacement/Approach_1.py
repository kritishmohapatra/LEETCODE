class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        r=[abs(i) for i in nums]
        r.sort()
        return (10**5)*r[-2]*r[-1]
