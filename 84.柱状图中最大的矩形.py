#
# @lc app=leetcode.cn id=84 lang=python3
#
# [84] 柱状图中最大的矩形
#

# @lc code=start
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        res = 0
        heights += [-1]
        st = [-1]

        for right , h in enumerate (heights):
            while len(st) > 1 and heights[st[-1]] >= h : 
                i = st.pop()
                left = st[-1]
                res = max(res , (right - left  - 1 ) * heights[i])
            st.append(right) 
        
                 
        

        return res
# @lc code=end

