class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minB = prices[0]
        maxProfit = 0
        for i in range(1, len(prices)):
            profit = prices[i] - minB
            maxProfit = max(maxProfit, profit)
            minB = min(minB, prices[i])
        return maxProfit
    