class Solution:
    def findCenter(self, edges: list[list[int]]) -> int: 
        node1, node1_status = edges[0][0], True
        node2, node2_status = edges[0][1], True

        for i in range(1, len(edges)):
            if node1 not in edges[i]:
                node1_status = False
            if node2 not in edges[i]:
                node2_status = False
        
        if node1_status == True:
            return node1
        if node2_status == True:
            return node2