# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {v: i for i, v in enumerate(inorder)}
        self.p_idx = 0
        def build(l,r):
            if l > r:
                return None
            root = TreeNode(preorder[self.p_idx])
            self.p_idx += 1
            i_idx = idx[root.val]

            root.left = build(l, i_idx-1)
            root.right = build(i_idx+1,r)
            return root
        return build(0,len(inorder)-1)
        