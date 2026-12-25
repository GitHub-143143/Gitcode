# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        flat = []
        def preorder(root):
            if root == None: return
            flat.append(root)
            preorder(root.left)
            preorder(root.right)
        preorder(root)
        for i in range(len(flat)-1):
            flat[i].left = None
            flat[i].right = flat[i+1]
        if len(flat)>0:
            flat[-1].left = None
            flat[-1].right = None