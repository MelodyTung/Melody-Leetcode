#
# @lc app=leetcode.cn id=152 lang=python3
#
# [152] 乘积最大子数组
#

# @lc code=start
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        f_min= 1
        f_max= 1
        res = -inf

        for x in nums : 
            f_max, f_min = max(f_max*x, f_min*x, x ) , min(f_max*x , f_min*x , x )
            res = max(res , f_max)
        return res 
        
# @lc code=end

