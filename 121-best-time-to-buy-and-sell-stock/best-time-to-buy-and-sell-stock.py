class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left = 0  # Buy
        right = 1  # Sell
        max_profit = 0
        while right < len(prices):
            current_profit = prices[right] - prices[left]
            if prices[left] < prices[right]:
                max_profit = max(current_profit, max_profit)
            else:
                left = right
            right += 1
        return max_profit
        # max=0
        # for i in range(s,len(prices)):
        #     print(prices[i])
        #     prices[i]>max
        #     max=prices[i]
        # print(min,max)

        # return max-min
    
            
        