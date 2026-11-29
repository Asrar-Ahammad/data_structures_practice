class tree_node:
    def __init__(self, val = 0, right = None, left = None):
        self.val = val
        self.right = right
        self.left = left


class inorder_traversal:
    def inorder(self, root: tree_node | None):
        res = []
        self.helper(root, res)
        return res
    
    def helper(self, root, res):
        if root is not None:
            res.append(root.val)
            self.helper(root.left, res)
            self.helper(root.right, res)