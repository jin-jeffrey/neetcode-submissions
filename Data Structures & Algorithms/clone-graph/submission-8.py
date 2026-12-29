"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return node
        
        cloneToCopy = {}

        def dfs(n):
        
            
            if n in cloneToCopy:
                return cloneToCopy[n]
            
            cloneToCopy[n] = Node(n.val, None)

            for nei in n.neighbors:
                cloneToCopy[n].neighbors.append(dfs(nei))
            
            return cloneToCopy[n]

        return dfs(node)
        
