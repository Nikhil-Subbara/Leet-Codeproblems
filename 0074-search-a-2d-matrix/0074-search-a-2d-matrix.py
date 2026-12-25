class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m = len(matrix)
        n = len(matrix[0])
        low = 0
        high = m*n-1
        while low <= high :
            mid = low +(high-low)//2
            row = mid // n
            col = mid % n
            if target == matrix[row][col]:
                return True
            elif target > matrix[row][col]:
                low = mid+1
            else:
                high = mid-1
        return False