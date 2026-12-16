# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def bfs(node):
            if not node:
                return 0
            
            depth = 0
            q = deque([node])

            while q:
                for i in range(len(q)):
                    child = q.popleft()
                    if child.left:
                        q.append(child.left)
                    if child.right:
                        q.append(child.right)
                depth += 1

            return depth

        return bfs(root)