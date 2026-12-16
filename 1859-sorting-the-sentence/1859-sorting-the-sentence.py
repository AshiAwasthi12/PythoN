class Solution:
    def sortSentence(self, s: str) -> str:
        a=s.split()
        for i in range(len(a)):
            for j in range(i+1,len(a)):
                if int(a[i][-1])>int(a[j][-1]):
                    a[i],a[j]=a[j],a[i]
        result=" ".join(word[:-1] for word in a)
        return result
        