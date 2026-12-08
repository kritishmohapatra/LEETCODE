class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        t=sum(nums)
        l=0
        mini=float("inf")
        ans=0
        n=len(nums)
        for i in range(n):
            l+=nums[i]
            la=l//(i+1)
            r=t-l
            if i==n-1:
                ra=0
            else:
                ra=r//(n-i-1)
            d=abs(la-ra)
            if d<mini:
                mini=d
                ans=i
        return ans