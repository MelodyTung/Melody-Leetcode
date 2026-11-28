#
# @lc app=leetcode.cn id=189 lang=python3
#
# [189] 轮转数组
#

# @lc code=start
class Solution:
    def reverse(self, nums, left, right):
        i , j = left, right 
        while i < j :
            nums[i], nums[j] = nums[j] , nums[i]
            i += 1
            j -= 1

        
    def rotate(self, nums: list[int], k: int) -> None:


        n = len(nums)
        k = k % n 
        self.reverse(nums, 0, n - 1)
        self.reverse(nums, 0, k-1)
        self.reverse(nums, k , n-1 )


        
        """
        Do not return anything, modify nums in-place instead.
        """
        
# @lc code=end

