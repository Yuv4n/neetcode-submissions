class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = float('inf')
        best = float('-inf')
        for price in prices:
            lowest = min(lowest, price)
            best = max(best, price - lowest)
        return best