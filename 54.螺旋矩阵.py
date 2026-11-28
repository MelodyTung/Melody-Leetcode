#
# @lc app=leetcode.cn id=54 lang=python3
#
# [54] 螺旋矩阵
#

# @lc code=start
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m,n=len(matrix), len(matrix[0])
        u,d,l,r = 0, m-1, 0, n-1
        res = []

        while 0<=u<=d<m and 0<=l<=r<n:
            for j in range(l,r+1):
                res.append(matrix[u][j])
            u+= 1

            for i in range(u,d+1):
                res.append(matrix[i][r])
            r-=1

            if l<=r and u<=d:
                for j in range(r,l-1,-1):
                    res.append(matrix[d][j])
                d-= 1

            if l<=r and u <=d:
                for i in range(d,u-1,-1):
                    res.append(matrix[i][l])
                l+=1

        return res

            


        
# @lc code=end

