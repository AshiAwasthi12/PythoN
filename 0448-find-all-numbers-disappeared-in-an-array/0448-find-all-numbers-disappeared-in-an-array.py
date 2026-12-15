class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
    

        m = len(nums)
        nums = set(nums)

        s = []

        for i in range(1, m+1):
            if i not in nums:
                s.append(i)

        return s
        