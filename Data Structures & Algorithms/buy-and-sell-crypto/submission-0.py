class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #sliding window
        l,r=0,1
        maxProfit=0
        while r<len(prices):
            runningProfit=prices[r]-prices[l]
            maxProfit=max(runningProfit,maxProfit)
            if prices[r]<prices[l]:
                l=r
            r+=1
        
        return maxProfit
        