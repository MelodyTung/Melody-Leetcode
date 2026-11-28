#
# @lc app=leetcode.cn id=80 lang=python3
#
# [80] 删除有序数组中的重复项 II
#

# @lc code=start
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        stack_size = 2
        for i in range(2, len(nums)):
            if nums[i] != nums[stack_size - 2]:
                nums[stack_size] = nums[i]
                stack_size += 1
        return min(len(nums), stack_size)


        
# @lc code=end

