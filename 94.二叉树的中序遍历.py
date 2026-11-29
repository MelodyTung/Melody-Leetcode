#
# @lc app=leetcode.cn id=94 lang=python3
#
# [94] 二叉树的中序遍历
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        res = []
        def dfs(root):
            if not root:
                return 

            if root.left:
                dfs(root.left)

            nonlocal res
            res.append(root.val)

            if root.right:
                dfs(root.right)

        dfs(root)
        return res

        

        
# @lc code=end

