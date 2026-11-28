#
# @lc app=leetcode.cn id=123 lang=python3
#
# [123] 买卖股票的最佳时机 III
#

# @lc code=start
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        k = 2
        f = [[-inf] * 2 for _ in range(k+2)]

        for j in range(1 ,  k+2):
            f[j][0] = 0

        for p in prices:
            for j in range(k+1, 1, -1 ):
                f[j][0] = max(f[j][0], f[j][1] + p)
                f[j][1] = max(f[j][1], f[j-1][0] - p )  

        return f[-1][0]

# @lc code=end

