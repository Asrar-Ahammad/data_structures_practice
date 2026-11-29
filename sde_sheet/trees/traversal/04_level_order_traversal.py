# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []
        self.traversal(root, res)
        return res

    def traversal(self, root, res):
        while root is not None:
            res.append(root.val)
            self.traversal(root.left, res)
            self.traversal(root.right, res)

sol = Solution()
root = [3,9,20,None,None,15,7]
