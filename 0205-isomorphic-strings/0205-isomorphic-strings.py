class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mapping={}
        reverse={}
        for i in range(len(s)):
            if s[i] in mapping:
                if mapping[s[i]]!=t[i]:
                    return False
            else:
                mapping[s[i]]=t[i]
            if t[i] in reverse:
                if reverse[t[i]]!=s[i]:
                    return False
            else:
                reverse[t[i]]=s[i]
        return True




        

        