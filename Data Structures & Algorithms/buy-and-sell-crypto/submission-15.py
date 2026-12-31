class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minBuy = prices[0]
        for i in range(1, len(prices)):
            maxprofit= max(maxprofit, prices[i] - minBuy)
            minBuy = min(minBuy, prices[i])
        return maxprofit
