"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node:
            return

        maps={}
        stack=[]
        stack.append(node)

        while stack:
            ele=stack.pop()

            if ele not in maps:
                maps[ele]=Node(val=ele.val)

            for nodex in ele.neighbors:
                if nodex not in maps:
                    maps[nodex]=Node(val=nodex.val)
                    stack.append(nodex)

                maps[ele].neighbors.append(maps[nodex])
        
        return maps[node]

