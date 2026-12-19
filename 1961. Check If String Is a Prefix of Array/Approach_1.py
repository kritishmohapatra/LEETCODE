class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp=""
        for w in words:
            temp+=w
            if temp==s:
                return True 
            if len(temp)>=len(s):
                return False
        return False