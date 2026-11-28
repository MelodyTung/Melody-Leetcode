#
# @lc app=leetcode.cn id=53 lang=python3
#
# [53] 最大子数组和
#

# @lc code=start
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        f = -inf
        r = -inf



        for x in nums:
            f = max(0,f) + x
            r = max(r, f)

        return r
        
# @lc code=end

