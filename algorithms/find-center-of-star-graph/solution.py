class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        first = set(edges[0])
        for edge in edges[1]:
           if edge in first:
             break
        return edge
