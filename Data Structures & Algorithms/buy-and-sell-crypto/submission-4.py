class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        '''

        Sliding window approach, keep two counters and iterate through the list.
        If we find a cheaper buying opportunity then move the left pointer.

        '''


        l = 0
        r = 0
        price = float("-inf")

        while r < len(prices):

            profit = prices[r] - prices[l]

            if prices[r] < prices[l]:
                l = r

            price = max(profit, price)
            r += 1

        return price

            
        










        