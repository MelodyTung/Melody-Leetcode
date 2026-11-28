#
# @lc app=leetcode.cn id=14 lang=python3
#
# [14] 最长公共前缀
#

# @lc code=start
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        s0 = strs[0]


        for j,c in enumerate(s0):
            for str in strs:
                if j == len(str) or str[j]!=c:
                    return str[:j] 
        return s0

    
# @lc code=end

