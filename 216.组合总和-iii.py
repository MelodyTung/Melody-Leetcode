#
# @lc app=leetcode.cn id=216 lang=python3
#
# [216] 组合总和 III
#

# @lc code=start
class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []
        path = []

        def dfs(i: int, left_sum: int) -> int:
            d = k - len(path)

            if left_sum < 0 or (i + i - d + 1) * d // 2 < left_sum:
                return

            if d == 0:
                res.append(path[:])
                return

            for j in range(i, d - 1, -1):
                path.append(j)
                dfs(j - 1, left_sum - j)

                path.pop()

        dfs(9, n)
        return res


# @lc code=end
