class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l=[]
        for i in nums:
            i=i**2
            l.append(i)
        a=sorted(l)
        return a
        
        

        