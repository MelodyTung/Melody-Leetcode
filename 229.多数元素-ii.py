#
# @lc app=leetcode.cn id=229 lang=python3
#
# [229] 多数元素 II
#

# @lc code=start

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1 , cand2 = None, None 
        cnt1, cnt2 = 0 , 0 

        for num in nums :
            if cand1 == num:
                cnt1 += 1
            elif cand2 == num:
                cnt2 += 1

            elif cnt1 == 0:
                cand1 = num
                cnt1 += 1
            elif cnt2 == 0:
                cand2 = num
                cnt2 += 1

            else:
                cnt1 -= 1
                cnt2 -= 1

        # 第二波
        cnt1, cnt2 = 0, 0 
        res = [] 
        n = len(nums)


        for num in nums:
            if cand1 == num:
                cnt1 += 1
            elif cand2 == num:
                cnt2 += 1

        if cnt1 > n//3:
            res.append(cand1)
        if cnt2 > n//3:
            res.append(cand2)


        return res
            

            


# @lc code=end
