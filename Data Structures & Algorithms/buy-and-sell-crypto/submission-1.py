class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start, profit, curr = 0,0,0

        for end in range(1, len(prices)):
            if prices[end] < prices[start]:
                start = end
            
            curr = prices[end]-prices[start]
        
            profit = max(profit, curr)
        return profit
