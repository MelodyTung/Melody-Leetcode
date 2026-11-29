#
# @lc app=leetcode.cn id=40 lang=python3
#
# [40] 组合总和 II
#

# @lc code=start
class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []
        path = []
        n = len(candidates)

        def dfs(i, k):
            if k == 0:
                res.append(path[:])
                return

            if i == n or k < 0:
                return

            j = i
            while j < n and candidates[i] == candidates[j]:
                j += 1
            dfs(j, k)
            path.append(candidates[i])

            dfs(i + 1, k - candidates[i])
            path.pop()

        dfs(0, target)
        return res


# @lc code=end
