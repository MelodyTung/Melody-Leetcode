#
# @lc app=leetcode.cn id=16 lang=python3
#
# [16] 最接近的三数之和
#
# https://leetcode.cn/problems/3sum-closest/description/
#
# algorithms
# Medium (44.92%)
# Likes:    1831
# Dislikes: 0
# Total Accepted:    719.5K
# Total Submissions: 1.6M
# Testcase Example:  '[-1,2,1,-4]\n1'
#
# 给定一个长度为 n 的整数数组 nums 和 一个整数 target。
# 
# 请你从 nums 中选出三个在 不同下标位置 的整数，使它们的和与 target 最接近。
# 
# 返回这三个数的和。
# 
# 假定每组输入只存在 恰好 一个解。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：nums = [-1,2,1,-4], target = 1
# 输出：2
# 解释：与 target 最接近的和是 2 (-1 + 2 + 1 = 2)。
# 
# 
# 示例 2：
# 
# 
# 输入：nums = [0,0,0], target = 1
# 输出：0
# 解释：与 target 最接近的和是 0（0 + 0 + 0 = 0）。
# 
# 
# 
# 提示：
# 
# 
# 3 <= nums.length <= 1000
# -1000 <= nums[i] <= 1000
# -10^4 <= target <= 10^4
# 
# 
#

# @lc code=start
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        n = len(nums)
        ans = +inf
        for i in range(n-2):
            x = nums[i]
            # optim1 
            if i and nums[i]==nums[i-1]:
                continue
            # optim 2
            s = x + nums[i + 1] + nums[i + 2]
            if s >= target:
                if s - target < abs(ans - target):
                    ans = s
                return ans

            # optim3
            s = x + nums[-1] + nums[-2]
            if s < target:
                if target-s < abs(ans - target):
                    ans = s
                continue

            # double pointer
            j, k = i+1 , n-1
            while j < k:
                s = x+ nums[k] + nums[j]
                if s==target:
                    return target
                elif abs(s-target) < abs(ans-target):
                    ans = s
                if s>target:
                    k-=1
                else:
                    j+=1

        return ans
        

        
# @lc code=end

