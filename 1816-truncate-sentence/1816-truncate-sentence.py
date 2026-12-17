class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        s=s.split()
        result=" ".join(s[:k])
        return result
        