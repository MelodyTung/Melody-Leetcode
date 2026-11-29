#
# @lc app=leetcode.cn id=85 lang=python3
#
# [85] 最大矩形
#

# @lc code=start
class Solution:
    def largestRectangle(self, heights:List[int]) -> int:
        ans = 0
        st = [-1]
        heights = heights + [-1]
        for right, h in enumerate(heights):
            while len(st) > 1 and heights[st[-1]] >= h:
                i = st.pop()
                left = st[-1]
                ans = max(ans, (right - left - 1 ) * (heights[i]))
            st.append(right)
        return ans

    
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        n = len(matrix[0])
        heights = [0] * (n + 1)
        res = 0
        for row in matrix:
            for col, c in enumerate(row):
                if c == '0':
                    heights[col] = 0
                else:
                    heights[col] += 1

            res = max(res, self.largestRectangle(heights))
        return res
        
# @lc code=end

