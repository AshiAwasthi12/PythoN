class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count=0
        for elem in nums:
            n=len(str(elem))
            if n%2==0:
                count+=1
        return count

        