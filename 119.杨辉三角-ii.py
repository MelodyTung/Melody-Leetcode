#
# @lc app=leetcode.cn id=119 lang=python3
#
# [119] 杨辉三角 II
#

# @lc code=start

MX = 34
c = [[1]*(i+1) for i in range(MX)]
for i in range(2 , MX):
    for j in range(1, i ):
        c[i][j] = c[i-1][j] + c[i-1][j-1]

class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        return c[rowIndex]
        
# @lc code=end


