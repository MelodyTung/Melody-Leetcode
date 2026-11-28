#
# @lc app=leetcode.cn id=414 lang=python3
#
# [414] 第三大的数
#

# @lc code=start
import random
class Solution:
    def thirdMax(self, nums) -> int :
        

        def quick_sort(arr, k):
            pivot = random.choice(nums)
            big = [x for x in nums if x > pivot]
            mid = [x for x in nums if x == pivot ]
            small = [x for x in nums if x < pivot ]

            if len(big) >= k:
                return quick_sort(big, k )
            elif len(big) + len(mid) < k :
                return quick_sort(small, k - len(big) - len(mid ))

            return pivot

        return quick_sort(set(nums), 3) 



# @lc code=end

