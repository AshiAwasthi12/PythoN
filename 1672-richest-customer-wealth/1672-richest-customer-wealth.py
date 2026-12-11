class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        sum1=0
        for i in accounts:
            sum_acc=sum(i)
            if sum_acc>sum1:
                sum1 = sum_acc
        return sum1
        

        