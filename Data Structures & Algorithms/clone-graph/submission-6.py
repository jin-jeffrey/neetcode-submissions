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
            return None
        
        nodes = dict()
        stack = [node]
        visited = set([node.val])
        while stack:
            curr_node = stack.pop()
            val = curr_node.val
            if val not in nodes:
                nodes[val] = Node(curr_node.val, [])
            
            neighbors = []

            for i in range(len(curr_node.neighbors)):
                neighbor_val = curr_node.neighbors[i].val
                if neighbor_val not in nodes:
                    nodes[neighbor_val] = Node(neighbor_val, [])
                neighbors.append(nodes[neighbor_val])
                if neighbor_val not in visited:
                    stack.append(curr_node.neighbors[i])
                    visited.add(neighbor_val)

            nodes[val].neighbors = neighbors
        
        return nodes[node.val]
