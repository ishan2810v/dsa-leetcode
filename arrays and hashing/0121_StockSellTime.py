class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minprice=prices[0]
        maxprofit=0
        for i in range(len(prices)):
            if prices[i]<minprice:
                minprice=prices[i]
            else:
                if (prices[i]-minprice>maxprofit):
                    maxprofit=prices[i]-minprice
        return maxprofit