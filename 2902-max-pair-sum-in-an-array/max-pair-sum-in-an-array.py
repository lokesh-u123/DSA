class Solution:
    def maxSum(self, nums: List[int]) -> int:
        
        x = [[] for _ in range(10)]
        n = len(nums)
        for i in range(n):
            a, b = 0, nums[i]
            while b != 0:
                a = max(a, b % 10)
                b //= 10
            x[a].append(nums[i])
        ans = -1
        for i in range(10):
            m = len(x[i])
            if m > 1:
                x[i].sort()
                ans = max(ans, x[i][m - 1] + x[i][m - 2])
        return ans
        