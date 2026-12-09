class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        temp=sorted(nums)
        d={}
        result=[]
        for i in range(len(temp)):
            if temp[i] not in d:
                d[temp[i]]=i
        for i in range(len(nums)):
            result.append(d[nums[i]])
        return result
            
            
