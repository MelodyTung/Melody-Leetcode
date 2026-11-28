#
# @lc app=leetcode.cn id=122 lang=python3
#
# [122] 买卖股票的最佳时机 II
#

# @lc code=start
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        p0 = 0
        p1 = -inf 

        for x in prices:
            p0, p1 = max(p0, p1 + x ), max(p1, p0 - x)


        return p0 
    

        
# @lc code=end


