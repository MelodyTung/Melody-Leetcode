#
# @lc app=leetcode.cn id=90 lang=python3
#
# [90] 子集 II
#

# @lc code=start
# 2026-11-29
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        path = []
        n = len(nums)

        def dfs(i: int ):
            if i == n:
                res.append(path[:])
                return 

            # 选 
            path.append(nums[i])
            dfs( i + 1 )
            path.pop()


            # 不选
            j = i 
            while j + 1 < n and nums[j] == nums[j+1]:
                j = j + 1

            dfs(j + 1)


        dfs(0)
        return res


# @lc code=end
