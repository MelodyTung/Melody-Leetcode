#
# @lc app=leetcode.cn id=118 lang=python3
#
# [118] 杨辉三角
#

# @lc code=start
class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        if numRows == 1:
            return [[1]]
        
        
        res = [[1]*(i+1) for i in range(numRows)]

        for i in range(2, numRows):
            for j in range(1, i):
                res[i][j] = res[i-1][j] + res[i-1][j-1]

        return res




        
        
# @lc code=end

