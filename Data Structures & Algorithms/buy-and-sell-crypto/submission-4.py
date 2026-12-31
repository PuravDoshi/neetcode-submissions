class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        profit = 0
        n = len(prices)
        for i in range(n):
            min_price = min(min_price, prices[i])
            profit = max(profit, prices[i] - min_price)
        return profit