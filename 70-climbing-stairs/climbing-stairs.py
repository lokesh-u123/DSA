class Solution:
    def climbStairs(self, n: int) -> int:
        if(n<=3):
            return n
        a=3
        b=2
        for i in range(n-3):
            a,b=a+b,a
            
        return a


        