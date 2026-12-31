import numpy as np
class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        #a = edges.size
        l = len(edges)
        res = np.array(edges).flatten()
        for num in res:
            c = res.tolist().count(num)
            if c == l:
                return num
        return 0