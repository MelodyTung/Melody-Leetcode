#
# @lc app=leetcode.cn id=40 lang=python3
#
# [40] 组合总和 II
#

# @lc code=start
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        path = []
        n = len(candidates)


        def dfs(i, k ):
            if k == 0:
                res.append(path[:])
                return 

            if i == n or k < 0 :
                return 

            dfs(i+1, k)

            path.append(candidates[i])
            dfs(i+1, k - candidates[i])
            path.pop()


        dfs(0, target)
        result = sorted({num for sublist in res for num in sublist})
        return result
# @lc code=end

