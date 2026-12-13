class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        l = 0
        res  = 0
        while l < len(prices):

            r = l + 1
            profit = 0
            for x in range(r, len(prices)):
                if prices[l] < prices[x]:
                    profit = prices[x] - prices[l]
                if profit > res:
                    res = profit
            
            l += 1
        
        return res
