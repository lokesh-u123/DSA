class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp = ""
        for ch in s:
            if ch.isalnum():
                temp += ch.lower()
        n=len(temp)
        left=0
        right=n-1
        while left<right:
            if temp[left]!=temp[right]:
                return False
            left+=1
            right-=1
        return True