class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy, maxProfit = prices[0], 0 

        for i in range(1, len(prices)):
            minBuy = min(minBuy, prices[i])
            maxProfit = max(maxProfit, prices[i] - minBuy)

        return maxProfit

