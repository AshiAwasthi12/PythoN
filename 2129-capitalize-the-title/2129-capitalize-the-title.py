class Solution:
    def capitalizeTitle(self, title: str) -> str:
        s=title.split()
        n=len(s)
        for i in range(n):
            if len(s[i])<=2:
                s[i]=s[i].lower()
            else:
                s[i]=s[i].capitalize()
        title=' '.join(s)
        return title
        