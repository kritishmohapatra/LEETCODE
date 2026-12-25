class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        total = 0.0
        for i in range(len(nums)):
            mx = mn = nums[i]
            for x in nums[i:]:
                mx, mn = max(mx, x), min(mn, x)
                total += mx / mn
        return total   