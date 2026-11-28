#
# @lc app=leetcode.cn id=169 lang=python3
#
# [169] 多数元素
#

# @lc code=start
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        vote = 0
        major = 0 
        for x in nums:
            if vote == 0:
                major = x
            if x == major:
                vote += 1
            else :
                vote -= 1


        return major 

            
                        
# @lc code=end

