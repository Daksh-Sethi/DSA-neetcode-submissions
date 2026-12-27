# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = [root]
        output = []
        level = 0
        while q:
            level = []
            for i in range(len(q)):
                t = q.pop(0)
                level.append(t.val)

                if t.left:
                    q.append(t.left)
                if t.right:
                    q.append(t.right)
            output.append(level)
        return output