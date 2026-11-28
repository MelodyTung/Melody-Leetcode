#
# @lc app=leetcode.cn id=289 lang=python3
#
# [289] 生命游戏
#

# @lc code=start
class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m, n = len(board), len(board[0])
        for i in range(m):
            for j in range(n):
                cnt = 0
                for x in range(-1,2):
                    for y in range(-1, 2):
                        if (x==0 and y==0) or (not(0<=i+x<m)) or (not (0<=j+y<n)):
                            continue
                        if board[i+x][j+y] == 1 or board[i+x][j+y]==2:cnt += 1
                if board[i][j] == 1 and (cnt < 2 or cnt > 3):board[i][j] = 2
                if board[i][j] == 0 and cnt == 3 :board[i][j] = 3

        for i in range(m):
            for j in range(n):
                board[i][j] %= 2
        
# @lc code=end

