class Solution:
    def checkRecord(self, s: str) -> bool:
        if "LLL" in s:
            return False
        count=0
        for i in s:
            if i=='A':
                count+=1
        if count>=2:
            return False
            
        
        return True



        