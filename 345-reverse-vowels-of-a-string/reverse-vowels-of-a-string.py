class Solution:
    def reverseVowels(self, s: str) -> str:
        n=len(s)
        left=0
        right=n-1
        chars=list(s)
        while left<right:
            if chars[left] not in "aeiouAEIOU" :
                left+=1
            elif chars[right] not in "aeiouAEIOU":
                right-=1
            else:
                chars[left],chars[right]=chars[right],chars[left]
                left+=1
                right-=1
                
        return "".join(chars)
             


        