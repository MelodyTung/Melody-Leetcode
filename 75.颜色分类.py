#
# @lc app=leetcode.cn id=75 lang=python3
#
# [75] 颜色分类
#

# @lc code=start
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        p0 = p1 = 0
        for i , x in enumerate(nums):
            # first step
            nums[i] = 2

            # second step
            if x <= 1:
                nums[p1] = 1
                p1 += 1

            if x == 0:
                nums[p0] = 0
                p0 += 1
        




        
# @lc code=end

