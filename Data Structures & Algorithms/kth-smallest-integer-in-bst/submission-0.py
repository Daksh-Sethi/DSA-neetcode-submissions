# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        q = [root]
        allelement = []
        while q:
            t = q.pop(0)
            allelement.append(t.val)
            if t.right:
                q.append(t.right)
            if t.left:
                q.append(t.left)
        return sorted(allelement)[k-1]