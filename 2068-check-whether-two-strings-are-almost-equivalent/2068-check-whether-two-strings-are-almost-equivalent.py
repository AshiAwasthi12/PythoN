class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        freq1={}
        for i in word1:
            if i in freq1:
                freq1[i]+=1
            else:
                freq1[i]=1
        freq2={}
        for i in word2:
            if i in freq2:
                freq2[i]+=1
            else:
                freq2[i]=1
        for word in "abcdefghijklmnopqrstuvwxyz":
            if abs(freq1.get(word,0)-freq2.get(word,0))>3:
                return  False
                break
        else:
            return True
         

        