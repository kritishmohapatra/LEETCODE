class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set(nums)
        for n in s:
            r=int(str(n)[::-1])
            if r not in s:
                return n
        return -1