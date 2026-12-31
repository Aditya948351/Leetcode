class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        u, v = edges[0]
        if u in edges[1]:
            return u
        return v