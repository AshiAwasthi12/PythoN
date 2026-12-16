class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        ans1=""
        ans2=""
        for i in word1:
            ans1+=i
        for j in word2:
            ans2+=j
        if ans1==ans2:
            return True
        else:
            return False


        