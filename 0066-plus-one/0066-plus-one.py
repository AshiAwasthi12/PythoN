class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        l=[]
        num=0
        for i in digits:
            num=num*10+i
        a=str(num+1)
        for i in a:
            l.append(int(i))
        return l
            
        