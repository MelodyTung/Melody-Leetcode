#
# @lc app=leetcode.cn id=268 lang=python3
#
# [268] 丢失的数字
#

# @lc code=start
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        xor = 0
        for i, x in enumerate(nums):
            xor ^= i ^ x

        return xor ^ len(nums)

        
        
        
# @lc code=end

