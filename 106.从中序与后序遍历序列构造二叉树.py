#
# @lc app=leetcode.cn id=106 lang=python3
#
# [106] 从中序与后序遍历序列构造二叉树
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        if not inorder:
            return None

        root_val = postorder[-1]
        left_size = inorder.index(root_val )
        left = self.buildTree(inorder[:left_size] , postorder[:left_size] )
        right = self.buildTree(inorder[1 + left_size : ], postorder[left_size:-1] )

        return TreeNode(root_val, left, right )
        
# @lc code=end

