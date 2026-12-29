class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit_max=0
        min_price=prices[0]
        for i in range(1,len(prices)):
            profit = prices[i]-min_price
            profit_max=max(profit,profit_max)
            min_price=min(prices[i],min_price)
        return profit_max

