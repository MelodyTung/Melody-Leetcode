#
# @lc app=leetcode.cn id=78 lang=python3
#
# [78] 子集
#

# @lc code=start
# class Solution:
#     def subsets(self, nums: list[int]) -> list[list[int]]:
#         res = []
#         path = []
#         n = len(nums)

#         def dfs(i: int) -> None:
#             if i == n:
#                 res.append(path[:])
#                 return

#             # 选
#             path.append(nums[i])
#             dfs(i + 1)
#             path.pop()
            
#             dfs(i + 1)

            

            

#         dfs(0)
#         return res
# class Solution:
#     def subsets(self, nums: list[int]) -> list[list[int]]:
#         res = []
#         for i in range(1 << len(nums)):
#             subset = [x for j,x in enumerate(nums) if i>>j&1 ]
#             res.append(subset)

#         return res


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = [] 
        path = [] 
        n =  len(nums) 

        def dfs( i : int ) -> None : 
            if i == n:
                res.append(path[:])
                return 

            # 不选
            dfs(i+1)

            # 选
            path.append(nums[i])
            dfs(i+1)
            path.pop() 

        dfs(0)
        return res

# @lc code=end
