#
# @lc app=leetcode.cn id=414 lang=python3
#
# [414] 第三大的数
#

# @lc code=start
import heapq

class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        hp = []
        seen = set()
        for x in nums:
            if x in seen:
                continue
            seen.add(x)
            heapq.heappush(hp, x)
            if len(hp) > 3:
                heapq.heappop(hp)

        return hp[0] if len(hp) == 3 else max(hp)

        




# @lc code=end

