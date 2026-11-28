#
# @lc app=leetcode.cn id=154 lang=python3
#
# [154] 寻找旋转排序数组中的最小值 II
#

# @lc code=start
class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        left,right=0,n-1
        while left < right:
            mid = (left + right) // 2
            x = nums[mid]
            if x == nums[right]:
                right -= 1
            elif x < nums[right]:
                right = mid
            else:
                left = mid + 1
        return nums[right]

        
    


# @lc code=end

