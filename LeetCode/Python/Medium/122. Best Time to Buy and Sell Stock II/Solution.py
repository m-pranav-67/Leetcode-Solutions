class Solution(object):
    def maxProfit(self, prices):
        def solve(i,cbuy):
            if i == len(prices):
                return 0
            if cbuy:
                b= -prices[i]+solve(i+1,False)
                skip = solve(i+1,True)
                return max(b,skip)
            else:
                sell= prices[i]+solve(i+1,True)
                skip=solve(i+1,False)
                return max(sell,skip)
        return solve(0,True)