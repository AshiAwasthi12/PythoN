class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l=[]
        for i in set(nums1):
            if i in set(nums2):
                l.append(i)
        return l
        
        