class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price=prices[0]
        profit=0

        for i in range(len(prices)):
            current_profit = prices[i]-min_price
            if current_profit>profit:
                profit=current_profit
            if prices[i]<min_price:
                min_price=prices[i]
        return profit