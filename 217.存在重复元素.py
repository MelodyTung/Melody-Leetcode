#
# @lc app=leetcode.cn id=217 lang=python3
#
# [217] 存在重复元素
#

# @lc code=start
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # 1 
        st = set()
        for x in nums:
            if x in st:
                return True
            st.add(x)


        return False 

    

        
# @lc code=end

