#
# @lc app=leetcode.cn id=20 lang=python3
#
# [20] 有效的括号
#

# @lc code=start
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {
            ')':'(',
            ']':'[',
            '}':'{'
        }

        n = len(s)
        if n%2==1:
            return False

        for c in s:
            if c not in d:
                stack.append(c)
            elif not stack or stack[-1]!=d[c]:
                return False
            else:
                stack.pop()


        return not stack 
                
# @lc code=end

