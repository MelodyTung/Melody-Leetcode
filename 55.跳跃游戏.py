#
# @lc app=leetcode.cn id=55 lang=python3
#
# [55] 跳跃游戏
#

# @lc code=start
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_reach = 0
        n = len(nums)
        for i , x in enumerate(nums):
            if i > max_reach:
                return False
            max_reach = max(max_reach, i + nums[i])

            if max_reach >= n-1:
                return True

        return True
    

# @lc code=end
