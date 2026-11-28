#
# @lc app=leetcode.cn id=219 lang=python3
#
# [219] 存在重复元素 II
#

# @lc code=start
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        st = set()
        for i, x in enumerate(nums):
            if x in st:
                return True

            st.add(x)

            if len(st) > k :
                st.remove(nums[i - k])


        return False
    
        
# @lc code=end

