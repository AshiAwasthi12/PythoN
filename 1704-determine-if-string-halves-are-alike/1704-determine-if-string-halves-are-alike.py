class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        n=len(s)
        a=s[:n//2]
        b=s[n//2:n+1]
        count1=0
        for i in a:
            if i in"aeiouAEIOU":
                count1+=1
        count2=0
        for j in b:
            if j in "aeiouAEIOU":
                count2+=1
        if count1==count2:
            return True
        else:
            return False




        