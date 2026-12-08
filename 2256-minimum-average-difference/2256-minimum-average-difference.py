class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = sum(nums)
        suma = 0

        minavg = float('inf')
        res = 0

        for i in range(n):
            suma += nums[i]
            sumb = total - suma

            avga = suma // (i + 1)

            if i == n - 1:
                avgb = 0
            else:
                avgb = sumb // (n - i - 1)

            avg = abs(avga - avgb)

            if minavg > avg:
                minavg = avg
                res = i

        return res