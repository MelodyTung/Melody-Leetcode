#
# @lc app=leetcode.cn id=79 lang=python3
#
# [79] 单词搜索
#

# @lc code=start
# class Solution:
#     def exist(self, board: list[list[str]], word: str) -> bool:
#         m, n = len(board), len(board[0])
#         cnt = Counter(c for row in board for c in row)

#         if cnt < Counter(word):
#             return False

#         if cnt[word[-1]] < cnt[word[0]]:
#             word = word[::-1]


#         def dfs(i: int, j: int, k: int) -> bool:
#             if board[i][j] != word[k]:
#                 return False
#             elif k == len(word) - 1:
#                 return True

#             board[i][j] = ""
#             for x, y in ((i, j - 1), (i, j + 1), (i + 1, j), (i - 1, j)):
#                 if 0 <= x < m and 0 <= y < n and dfs(x, y, k + 1):
#                     return True

#             board[i][j] = word[k]
#             return False

#         return any(dfs(i, j, 0) for i in range(m) for j in range(n))

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        cnt = Counter(c for row in board for c in row )
        if cnt < Counter(word) : 
            return False 

        if cnt[word[-1]] < cnt[word[0]]:
            word = word[::-1]

        m, n = len(board), len(board[0])


        def dfs(i:int, j:int , k:int )-> bool:
            if board[i][j] != word[k]:
                return False 

            elif k == len(word) - 1:
                return True  

            board[i][j] = ''
            for x, y in ((i+1,j), (i-1,j), (i,j+1), (i,j-1)):
                if 0<=x<m and 0<=y<n and dfs(x,y,k+1):
                    return True
            board[i][j] = word[k]

        return any(dfs(i, j, 0) for i in range(m) for j in range(n))

# @lc code=end
