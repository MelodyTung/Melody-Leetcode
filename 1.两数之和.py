#
# @lc app=leetcode.cn id=1 lang=python
#
# [1] 两数之和
#

# @lc code=start
class Solution(object):
    def twoSum(self, nums, target):
        d = {} 
        for i, x in enumerate(nums):
            if target - x in d : 
                return [i , d[target - x ]]
            d[x] = i
            
        
        
# @lc code=end

