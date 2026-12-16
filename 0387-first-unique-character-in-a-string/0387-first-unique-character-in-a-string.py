class Solution:
    def firstUniqChar(self, s: str) -> int:
        ans=-1
        for i in range(len(s)):
            a=s.count(s[i])
            if a==1:
                ans=i
                break
        return ans


        