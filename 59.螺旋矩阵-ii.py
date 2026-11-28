#
# @lc app=leetcode.cn id=59 lang=python3
#
# [59] 螺旋矩阵 II
#

# @lc code=start
class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        u = 0
        d = n-1
        l = 0
        r = n-1

        val = 1 
        res = [[1]*n for _ in range(n)]

        while u <= d and l <= r :
            for j in range(l, r+1 ):
                res[u][j] = val
                val += 1
            u+=1

            for i in range(u, d+1):
                res[i][r] = val
                val+= 1
            r -= 1

            if u<=d and l<=r :
                for j in range(r,l-1,-1):
                    res[d][j] = val
                    val += 1
                d -= 1

                for i in range(d, u-1, -1):
                    res[i][l] = val
                    val += 1
                l += 1

        return res


                
                
        
# @lc code=end

