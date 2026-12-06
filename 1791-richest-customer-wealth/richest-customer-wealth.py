class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        highest=0
        for i in accounts:
            wealth=0
            for j in i:
                wealth+=j
            if wealth>highest:
                highest=wealth
            
        
        return highest

                
        
