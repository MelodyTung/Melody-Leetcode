#
# @lc app=leetcode.cn id=13 lang=python3
#
# [13] 罗马数字转整数
#

# @lc code=start
# 单个罗马数字到整数的映射
d = {
    'I':1,
    'V':5,
    'X':10,
    'L':50,
    'C':100,
    'D':500,
    'M':1000
}

class Solution:
    def romanToInt(self, s: str) -> int:
        ans = 0
        for x,y in pairwise(s):
            if d[x] < d[y]:
                ans -= d[x]
            else:
                ans += d[x]
        return ans + d[s[-1]]



        

        
# @lc code=end
