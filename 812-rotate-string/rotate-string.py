class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        new_s=s+s
        return len(s)==len(goal) and goal in new_s
            

        # return goal in new_s
        # if new_s==goal:
        #     return True
        # return False 


        