class Solution:
    def buildTree(self, preorder, inorder):
        idx_map = {val: idx for idx, val in enumerate(inorder)}
        self.pre_idx = 0

        def helper(left, right):
            if left > right:
                return None

            val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(val)
            index = idx_map[val]

            root.left = helper(left, index - 1)
            root.right = helper(index + 1, right)

            return root

        return helper(0, len(inorder) - 1)