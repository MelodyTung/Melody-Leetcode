#
# @lc app=leetcode.cn id=56 lang=python3
#
# [56] 合并区间
#

# @lc code=start
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        res = []
        intervals.sort(key = lambda x: x[0])

        for x in intervals:
            if res and res[-1][1] >= x[0]:
                res[-1][1] = max(res[-1][1], x[1])
            else:
                res.append(x)

        return res


        
# @lc code=end

