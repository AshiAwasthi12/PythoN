class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        sum=0
        for i in range(len(nums)+1):
            sum+=i
        sume=0
        for elem in nums:
            sume+=elem
        difference=sum-sume
        return difference


        