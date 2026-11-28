#
# @lc app=leetcode.cn id=162 lang=python3
#
# [162] 寻找峰值
#

# @lc code=start
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        n = len(nums)
        


        left, right = 0, n - 1
        while left < right :
            mid = (left + right) // 2

            if nums[mid] < nums[mid + 1]:
                left = mid + 1
                
            else :
                right = mid 
        return left 

























        # for i, x in enumerate(nums):
        #     if x < peak_val:
        #         return peak_index

        #     else:
        #         peak_val = max(peak_val, x)
        #         peak_index = i
        # return peak_index if peak_val != -inf else 0
    
        
# @lc code=end

