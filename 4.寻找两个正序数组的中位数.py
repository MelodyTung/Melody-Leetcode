#
# @lc app=leetcode.cn id=4 lang=python3
#
# [4] 寻找两个正序数组的中位数
#
# https://leetcode.cn/problems/median-of-two-sorted-arrays/description/
#
# algorithms
# Hard (45.06%)
# Likes:    8085
# Dislikes: 0
# Total Accepted:    1.6M
# Total Submissions: 3.5M
# Testcase Example:  '[1,3]\n[2]'
#
# 给定两个大小分别为 m 和 n 的正序（从小到大）数组 nums1 和 nums2。请你找出并返回这两个正序数组的 中位数 。
# 
# 算法的时间复杂度应该为 O(log (m+n)) 。
# 
# 
# 
# 示例 1：
# 
# 
# 输入：nums1 = [1,3], nums2 = [2]
# 输出：2.00000
# 解释：合并数组 = [1,2,3] ，中位数 2
# 
# 
# 示例 2：
# 
# 
# 输入：nums1 = [1,2], nums2 = [3,4]
# 输出：2.50000
# 解释：合并数组 = [1,2,3,4] ，中位数 (2 + 3) / 2 = 2.5
# 
# 
# 
# 
# 
# 
# 提示：
# 
# 
# nums1.length == m
# nums2.length == n
# 0 <= m <= 1000
# 0 <= n <= 1000
# 1 <= m + n <= 2000
# -10^6 <= nums1[i], nums2[i] <= 10^6
# 
# 
#

# @lc code=start
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        # 循环不变量 a[left] <= b[j+1]
        # 循环不变量 a[right] > b[j+1]
        left, right = -1, m
        while left + 1 < right:
            i = (left + right) // 2
            j = (m + n - 3) // 2 - i
            if nums1[i] <= nums2[j + 1]:
                left = i
            else:
                right = i

        i = left
        j = (m + n - 3) // 2 - i
        ai = nums1[i] if i >= 0 else -inf
        bj = nums2[j] if j >= 0 else -inf
        ai1 = nums1[i + 1] if i + 1 < m else inf
        bj1 = nums2[j + 1] if j + 1 < n else inf

        max1 = max(ai, bj)
        min2 = min(ai1, bj1)
        return max1 if (m + n) % 2 else (max1 + min2) / 2
      
# @lc code=end

