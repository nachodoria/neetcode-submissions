class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        l, r = 0, 1
        maxD = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                maxD = max(maxD, (prices[r] - prices[l]))
            else:
                l=r
            r+=1
        return maxD
            