class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        maxp=0
        j=0
        for i in range(1,n):
            profit=prices[i] - prices[j]
            if profit > maxp:
                maxp=profit
            elif profit < 0:
                j=i
        return maxp