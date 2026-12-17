class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        result="".join([i for i in s if i.isalnum()])
        temp=result
        result=result[::-1]
        if result==temp:
            return True
        else:
            return False