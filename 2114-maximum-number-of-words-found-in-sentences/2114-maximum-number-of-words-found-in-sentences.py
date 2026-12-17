class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        maximum=0
        for i in sentences:
            word=i.split()
            count=len(word)
            if count>maximum:
                maximum=count
        return maximum
        
        