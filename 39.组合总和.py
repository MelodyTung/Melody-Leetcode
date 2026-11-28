#
# @lc app=leetcode.cn id=39 lang=python3
#
# [39] 组合总和
#

# @lc code=start
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        res = []
        path = []


        def dfs(i,k):
            if k == 0:
                res.append(path[:])
                return

            if i == n or k < 0:
                return

            dfs(i+1, k)

            path.append(candidates[i])
            dfs(i,k - candidates[i])
            path.pop()

        dfs(0, target)
        return res


        
# @lc code=end

