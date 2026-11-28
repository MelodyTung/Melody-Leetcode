#
# @lc app=leetcode.cn id=120 lang=python3
#
# [120] 三角形最小路径和
#

# @lc code=start
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)


        dp = [float('inf')] * n

        dp[0] = triangle[0][0]

        for i in range(1, n):
            for j in range(i, -1, -1 ):
                if j == 0:
                    dp[j] = dp[j] + triangle[i][j]

                elif j == i:
                    dp[j] = dp[j-1] + triangle[i][j]

                else :
                    dp[j] = min(dp[j], dp[j-1]) + triangle[i][j]


        return min(dp)

        
        
# @lc code=end

