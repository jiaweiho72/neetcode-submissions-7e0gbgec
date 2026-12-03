# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """
        3 Dec 2026
        - BFS
        - rightmost may be None so you must keep track of the rightmost and not just return the last element
        BFS to avoid visiting and counting a none row as a row, don't visit if is None
        - instead you could visit None nodes and check if the current node is None. Skip is none

        - at the end need to check rightmost as empty tree or tree where last level all none may
        cause you to add an extra None
        """

        from collections import deque
        
        queue = deque([root])
        result = []
        while queue:
            level_size = len(queue)
            right_most = None
            for i in range(level_size):
                cur_node = queue.popleft()
                if not cur_node: # not none
                    continue
                right_most = cur_node.val
                
                # visit neighbours
                queue.append(cur_node.left)
                queue.append(cur_node.right)
            if right_most: # final row may be empty
                result.append(right_most)

        return result









        """
        20 Jul 2026
        - return right side value
        
        solution
        - BFS
            - level order
            - track the rightmost element, constantly update the rightmost
                as the right most may be none and you need the next non-null rightmost


        mistake: 
        'if level_rightmost' i used the value to check if None, but value = 0 also counted in
        """

        from collections import deque
        def bfs(root):
            q = deque([root])
            result = []

            while q:
                level_size = len(q)
                level_rightmost_node = None
                for i in range(level_size):
                    cur = q.popleft()
                    if not cur: # ignore if none
                        continue
                    
                    level_rightmost_node = cur
                    # visit neighbours (must visit left before right)
                    q.append(cur.left)
                    q.append(cur.right)
                
                if level_rightmost_node:
                    result.append(level_rightmost_node.val)
                    
            return result
        
        return bfs(root)