#
# @lc app=leetcode.cn id=238 lang=python3
#
# [238] 除了自身以外数组的乘积
#

# @lc code=start
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        arr_prefix = [1]*n
        arr_suffix = [1]*n

        for i in range(1, n ):
            arr_prefix[i] = arr_prefix[i-1] * nums[i-1]

        for j in range(n-2, -1 , -1 ) :
            arr_suffix[j] = arr_suffix[j+1] * nums[j+1]


        res = [1] * n
        for i in range(n):
            res[i] = arr_prefix[i] * arr_suffix[i]
        return res
    


        
# @lc code=end

