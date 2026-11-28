#
# @lc app=leetcode.cn id=128 lang=python3
#
# [128] 最长连续序列
#

# @lc code=start
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        
        
        if not nums:
            return 0
        if len(nums) == 1:
            return 1

        
        
        res = 1
        for i , x in enumerate(nums):
            if x - 1 in nums:
                continue

            y = x
            cur = 1
            while y + 1 in nums :
                cur += 1
                res = max(res, cur )
                y += 1 
        return res 


        
# @lc code=end

