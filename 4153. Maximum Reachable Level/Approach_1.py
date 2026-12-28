class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        l=x
        tl=t
        while l<100:
            c=fastRate if l<70 else slowRate
            if tl>=c:
                tl-=c
                l+=1
            else:
                break 
        return l