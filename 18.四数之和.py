#
# @lc app=leetcode.cn id=18 lang=python3
#
# [18] 四数之和
#
# https://leetcode.cn/problems/4sum/description/
#
# algorithms
# Medium (37.00%)
# Likes:    2210
# Dislikes: 0
# Total Accepted:    812.2K
# Total Submissions: 2.2M
# Testcase Example:  '[1,0,-1,0,-2,2]\n0'
#
# 给你一个由 n 个整数组成的数组 nums ，和一个目标值 target 。请你找出并返回满足下述全部条件且不重复的四元组 [nums[a],
# nums[b], nums[c], nums[d]] （若两个四元组元素一一对应，则认为两个四元组重复）：
# 
# 
# 0 <= a, b, c, d < n
# a、b、c 和 d 互不相同
# nums[a] + nums[b] + nums[c] + nums[d] == target
# 
# 
# 你可以按 任意顺序 返回答案 。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：nums = [1,0,-1,0,-2,2], target = 0
# 输出：[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
# 
# 
# 示例 2：
# 
# 
# 输入：nums = [2,2,2,2,2], target = 8
# 输出：[[2,2,2,2]]
# 
# 
# 
# 
# 提示：
# 
# 
# 1 <= nums.length <= 200
# -10^9 <= nums[i] <= 10^9
# -10^9 <= target <= 10^9
# 
# 
#

# @lc code=start
class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        if len(nums)<4:
            return []
        
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n-3):
            x = nums[i]
            # optim1
            if i and nums[i] == nums[i-1]:
                continue
            #optim2
            if x + nums[i+1] + nums[i+2] + nums[i+3] > target:
                break

            # optim3
            if x + nums[-1] + nums[-2] + nums[-3] < target:
                continue

            for j in range(i+1, n-2):
                y = nums[j]
                if j>i+1 and nums[j]==nums[j - 1]:
                    continue

                if x+  y + nums[j+1] + nums[j+2]>target:
                    break

                if x + y + nums[-1] + nums[-2] < target:
                    continue

                m, l = j+1, n-1
                while m < l:
                    total = nums[i] + nums[j] + nums[m] + nums[l]
                    if total < target:
                        m += 1
                    elif total > target:
                        l -= 1
                    else:
                        res.append([nums[i], nums[j], nums[m], nums[l]])
                        m+=1
                        while m<l and nums[m]==nums[m-1]:
                            m += 1
                        l-=1
                        while m<l and nums[l] == nums[l+1]:
                            l -= 1


        return res


            

        
# @lc code=end

