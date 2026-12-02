# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        gNodes = 0
        def inorderMaxCheck(node, mxVal):
            if not node:
                return
            nonlocal gNodes
            if node.val >= mxVal:
                gNodes += 1
                mxVal = node.val
            inorderMaxCheck(node.left, mxVal)
            inorderMaxCheck(node.right, mxVal)
        inorderMaxCheck(root, -math.inf)
        return gNodes