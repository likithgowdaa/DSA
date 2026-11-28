class Solution:
    def buildTree(self, inorder, postorder):
        idx_map = {val: idx for idx, val in enumerate(inorder)}

        def helper(left, right):
            if left > right:
                return None

            val = postorder.pop()
            root = TreeNode(val)
            index = idx_map[val]

            root.right = helper(index + 1, right)
            root.left = helper(left, index - 1)

            return root

        return helper(0, len(inorder) - 1)