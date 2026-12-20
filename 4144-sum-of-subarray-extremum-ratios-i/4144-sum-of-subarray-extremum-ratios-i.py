class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: float
        """
        result = []
        n = len(nums)
        for i in range (0,n):
            for j in range (i,n):
                a = max(nums[i:j+1])
                b = min(nums[i:j+1])
                res = float(a) / float(b)
                result.append(res)
        ans = sum(result)
        return ans