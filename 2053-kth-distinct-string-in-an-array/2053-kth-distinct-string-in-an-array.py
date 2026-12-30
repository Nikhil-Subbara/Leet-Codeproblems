class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        arr2 = set(arr)
        if len(arr2) == len(arr):
            return arr[k-1]
        count = 0
        for i in range(0,len(arr)):
            if arr[i] in arr[i+1:] or arr[i] in arr[:i]:
                continue
            else:
                count+=1
            if count == k:
                return arr[i]
        return ""