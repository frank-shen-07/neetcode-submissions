class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_price = prices[0]

        for i in range(len(prices)):
            min_price = min(prices[i], min_price)
            curr_profit = prices[i] - min_price
            max_profit = max(max_profit, curr_profit)

        return max_profit


        