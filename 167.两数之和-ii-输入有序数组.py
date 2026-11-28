#
# @lc app=leetcode.cn id=167 lang=python3
#
# [167] 两数之和 II - 输入有序数组
#

# @lc code=start
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)
        left , right = 0, n- 1
        while True:
            s = numbers[left] + numbers[right]
            if s == target:
                return [left+1, right + 1]
            elif s < target:
                left += 1
            else :
                right -= 1


        return [left+1, right+ 1]
        
# @lc code=end

