from collections import Counter
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        p=dict(Counter(arr))
        ans=[]
        for i in  arr:
            if p[i]==1:
                ans.append(i)
        if len(ans)<k:
            return ""
        else:
            return ans[k-1]


        